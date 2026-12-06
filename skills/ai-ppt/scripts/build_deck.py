# -*- coding: utf-8 -*-
"""Assemble a full-bleed image PPTX with speaker notes and optional embedded local video.

Usage:
    python build_deck.py <manifest.json>

Manifest schema (UTF-8 JSON):
{
  "output": "deck.pptx",                        # relative paths resolve against the manifest's folder
  "cache_dir": "pages",                         # optional, defaults to <output_dir>/_pages
  "slide_size": [13.333, 7.5],                  # optional, inches, default 16:9
  "max_width": 2000,                            # optional, downscale guard for file size
  "jpeg_quality": 90,                           # optional
  "slides": [
    {"image": "<https URL or local png/jpg>", "notes": "speaker script text"},
    {"image": "...", "notes": "...",
     "video": {"path": "clip.mp4", "poster": "poster.jpg",
               "rect": [left, top, width, height]}}   # inches
  ]
}

Notes:
- Every page image is stretched to the full slide; keep image aspect == slide aspect.
- Video is embedded (not linked) so the deck stays portable; poster shows before playback.
- On PermissionError (file open in Office) saves to "<name>_new.pptx" instead.
"""
import json
import os
import sys
import urllib.request

from PIL import Image
from pptx import Presentation
from pptx.util import Inches


def resolve_path(src, base_dir):
    """URLs pass through; relative paths resolve against the manifest's own folder."""
    if not src:
        return src
    if src.startswith('http://') or src.startswith('https://'):
        return src
    if os.path.isabs(src):
        return src
    return os.path.normpath(os.path.join(base_dir, src))


def resolve_image(src, cache_dir, index, max_width, quality):
    """Download if URL, then normalize to an optimized JPG. Returns jpg path."""
    os.makedirs(cache_dir, exist_ok=True)
    if src.startswith('http://') or src.startswith('https://'):
        raw = os.path.join(cache_dir, 'page_%02d_src.png' % (index + 1))
        if not os.path.exists(raw):
            req = urllib.request.Request(src, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=120) as resp, open(raw, 'wb') as fh:
                fh.write(resp.read())
    else:
        raw = src
    if not os.path.exists(raw):
        raise FileNotFoundError('page image not found: %s' % raw)

    im = Image.open(raw)
    aspect = im.width / float(im.height)
    if im.mode != 'RGB':
        im = im.convert('RGB')
    if max_width and im.width > max_width:
        im = im.resize((max_width, int(round(im.height * max_width / float(im.width)))), Image.LANCZOS)
    dst = os.path.join(cache_dir, 'page_%02d.jpg' % (index + 1))
    im.save(dst, quality=quality, optimize=True)
    return dst, aspect


def build(manifest_path):
    with open(manifest_path, 'r', encoding='utf-8') as fh:
        cfg = json.load(fh)

    base_dir = os.path.dirname(os.path.abspath(manifest_path))
    out = resolve_path(cfg['output'], base_dir)
    out_dir = os.path.dirname(os.path.abspath(out))
    os.makedirs(out_dir, exist_ok=True)
    cache_dir = resolve_path(cfg.get('cache_dir'), base_dir) or os.path.join(out_dir, '_pages')
    sw, sh = cfg.get('slide_size', [13.333, 7.5])
    max_width = cfg.get('max_width', 2000)
    quality = cfg.get('jpeg_quality', 90)
    slides_cfg = cfg['slides']
    if not slides_cfg:
        raise ValueError('manifest.slides is empty')

    prs = Presentation()
    prs.slide_width = Inches(sw)
    prs.slide_height = Inches(sh)
    blank = prs.slide_layouts[6]
    target_aspect = float(sw) / float(sh)
    warnings = []

    for i, item in enumerate(slides_cfg):
        src = resolve_path(item['image'], base_dir)
        jpg, aspect = resolve_image(src, cache_dir, i, max_width, quality)
        if abs(aspect - target_aspect) > 0.02:
            warnings.append('page %d aspect %.3f != slide %.3f (will look stretched)'
                            % (i + 1, aspect, target_aspect))
        slide = prs.slides.add_slide(blank)
        slide.shapes.add_picture(jpg, 0, 0, width=prs.slide_width, height=prs.slide_height)

        vid = item.get('video')
        if vid:
            left, top, width, height = vid['rect']
            vpath = resolve_path(vid['path'], base_dir)
            poster = resolve_path(vid.get('poster'), base_dir)
            try:
                slide.shapes.add_movie(vpath, Inches(left), Inches(top),
                                       Inches(width), Inches(height),
                                       poster_frame_image=poster, mime_type='video/mp4')
            except Exception as exc:  # codec/container rejected -> keep poster still frame
                warnings.append('page %d video embed failed (%s); poster used' % (i + 1, exc))
                if poster:
                    slide.shapes.add_picture(poster, Inches(left), Inches(top),
                                             Inches(width), Inches(height))

        notes = item.get('notes', '')
        if isinstance(notes, (list, tuple)):
            notes = '\n'.join(notes)
        if notes:
            slide.notes_slide.notes_text_frame.text = notes

    saved = out
    try:
        prs.save(out)
    except PermissionError:
        saved = os.path.splitext(out)[0] + '_new.pptx'
        prs.save(saved)
        warnings.append('output locked by Office; saved to %s' % saved)

    print(json.dumps({'saved': saved, 'bytes': os.path.getsize(saved),
                      'slides': len(slides_cfg), 'warnings': warnings},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    build(sys.argv[1])
