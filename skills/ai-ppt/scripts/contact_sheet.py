# -*- coding: utf-8 -*-
"""Tile finished page images into one overview image, for judging the deck's rhythm.

Usage:
    python scripts/contact_sheet.py --dir <pages_dir> --out sheet.jpg
    python scripts/contact_sheet.py --manifest <manifest.json> --out sheet.jpg

Options:
    --cols N     columns in the grid (default 4)
    --cell W     thumbnail width in px (default 480)
    --gap G      gap between cells in px (default 12)
    --bg RRGGBB  surround colour (default 2E3338)

What this is for: at thumbnail size the text is unreadable, so this sheet is NOT for
proofreading. It shows layout, colour and density side by side, which is how you spot
pages that look identical, pages that are too empty, and pages that broke the palette.
Proofread the full-size pages separately.
"""
import argparse
import fnmatch
import json
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

IMAGE_EXT = ('.png', '.jpg', '.jpeg', '.webp')
FONT_CANDIDATES = [
    'C:/Windows/Fonts/arialbd.ttf',
    'C:/Windows/Fonts/msyhbd.ttc',
    '/System/Library/Fonts/Supplemental/Arial Bold.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
]


def natural_key(name):
    """Sort p1, p2, ..., p10 in numeric order rather than p1, p10, p2."""
    return [int(tok) if tok.isdigit() else tok.lower() for tok in re.split(r'(\d+)', name)]


def load_font(size):
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                pass
    return ImageFont.load_default()


def collect_from_dir(directory, pattern=None):
    names = [n for n in os.listdir(directory) if n.lower().endswith(IMAGE_EXT)]
    if pattern:
        names = [n for n in names if fnmatch.fnmatch(n.lower(), pattern.lower())]
    return [os.path.join(directory, n) for n in sorted(names, key=natural_key)]


def collect_from_manifest(manifest_path):
    with open(manifest_path, 'r', encoding='utf-8') as fh:
        cfg = json.load(fh)
    base = os.path.dirname(os.path.abspath(manifest_path))
    paths = []
    for i, item in enumerate(cfg.get('slides', [])):
        src = item.get('image', '')
        if not src or src.startswith('http://') or src.startswith('https://'):
            print('  skip page %d: image is a URL, download it first' % (i + 1))
            continue
        paths.append(src if os.path.isabs(src) else os.path.normpath(os.path.join(base, src)))
    return paths


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument('--dir', help='folder of finished page images')
    src.add_argument('--manifest', help='manifest.json; local image paths are used')
    ap.add_argument('--out', required=True, help='output image path')
    ap.add_argument('--pattern', help='with --dir: only files matching this glob, '
                                      'e.g. "p*.png". Use it when build_deck has '
                                      'written its own page_NN.jpg into the same folder.')
    ap.add_argument('--cols', type=int, default=4)
    ap.add_argument('--cell', type=int, default=480)
    ap.add_argument('--gap', type=int, default=12)
    ap.add_argument('--bg', default='2E3338')
    args = ap.parse_args()

    paths = (collect_from_dir(args.dir, args.pattern) if args.dir
             else collect_from_manifest(args.manifest))
    paths = [p for p in paths if os.path.exists(p)]
    if not paths:
        print('no page images found', file=sys.stderr)
        return 1

    cols = max(1, min(args.cols, len(paths)))
    rows = (len(paths) + cols - 1) // cols
    cell_w = args.cell
    cell_h = int(round(cell_w * 9 / 16.0))
    gap = args.gap
    pad = gap
    label_h = max(18, int(cell_w * 0.05))
    font = load_font(int(label_h * 0.72))

    sheet_w = pad * 2 + cols * cell_w + (cols - 1) * gap
    sheet_h = pad * 2 + rows * cell_h + (rows - 1) * gap
    sheet = Image.new('RGB', (sheet_w, sheet_h), '#' + args.bg.lstrip('#'))
    draw = ImageDraw.Draw(sheet)

    for idx, path in enumerate(paths):
        r, c = divmod(idx, cols)
        x = pad + c * (cell_w + gap)
        y = pad + r * (cell_h + gap)
        im = Image.open(path).convert('RGB')
        im.thumbnail((cell_w, cell_h), Image.LANCZOS)
        sheet.paste(im, (x + (cell_w - im.width) // 2, y + (cell_h - im.height) // 2))
        badge = str(idx + 1)
        tw = int(draw.textlength(badge, font=font))
        draw.rectangle([x, y, x + tw + 10, y + label_h], fill='#000000')
        draw.text((x + 5, y + 1), badge, fill='#FFFFFF', font=font)

    out_dir = os.path.dirname(os.path.abspath(args.out))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    sheet.save(args.out, quality=88, optimize=True)
    print(json.dumps({'saved': os.path.abspath(args.out), 'pages': len(paths),
                      'grid': '%dx%d' % (cols, rows), 'size': list(sheet.size)},
                     ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
