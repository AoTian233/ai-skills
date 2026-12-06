# -*- coding: utf-8 -*-
"""Shrink a source clip for embedding and grab a poster frame.

Usage:
    python prep_video.py --input <src.mp4> --out-dir <dir> [--crf 26] [--fps 30]
                         [--max-height 1080] [--poster-at 2] [--name clip]

Produces <out-dir>/<name>.mp4 and <out-dir>/<name>_poster.jpg, prints a JSON report
with source/target metadata. Uses the ffmpeg binary bundled with imageio_ffmpeg,
so no system ffmpeg install is required.
"""
import argparse
import json
import os
import re
import subprocess

import imageio_ffmpeg


def probe(ffmpeg, path):
    proc = subprocess.run([ffmpeg, '-hide_banner', '-i', path],
                          capture_output=True, encoding='utf-8', errors='replace')
    text = proc.stderr or ''
    size = re.search(r'(\d{2,5})x(\d{2,5})', text)
    dur = re.search(r'Duration:\s*(\d+):(\d+):(\d+\.\d+)', text)
    seconds = None
    if dur:
        seconds = int(dur.group(1)) * 3600 + int(dur.group(2)) * 60 + float(dur.group(3))
    return {
        'width': int(size.group(1)) if size else None,
        'height': int(size.group(2)) if size else None,
        'duration_s': round(seconds, 2) if seconds else None,
        'has_audio': ' Audio: ' in text,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    ap.add_argument('--out-dir', required=True)
    ap.add_argument('--crf', type=int, default=26)
    ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--max-height', type=int, default=1080)
    ap.add_argument('--poster-at', type=float, default=2.0)
    ap.add_argument('--name', default='clip')
    args = ap.parse_args()

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    os.makedirs(args.out_dir, exist_ok=True)
    src_info = probe(ffmpeg, args.input)
    dst = os.path.join(args.out_dir, args.name + '.mp4')
    poster = os.path.join(args.out_dir, args.name + '_poster.jpg')

    cmd = [ffmpeg, '-y', '-i', args.input, '-c:v', 'libx264', '-preset', 'medium',
           '-crf', str(args.crf), '-pix_fmt', 'yuv420p', '-r', str(args.fps),
           '-movflags', '+faststart']
    if src_info['height'] and src_info['height'] > args.max_height:
        cmd += ['-vf', 'scale=-2:%d' % args.max_height]
    if src_info['has_audio']:
        cmd += ['-c:a', 'aac', '-b:a', '128k']
    else:
        cmd += ['-an']
    cmd += [dst]
    proc = subprocess.run(cmd, capture_output=True, encoding='utf-8', errors='replace')
    if proc.returncode != 0 or not os.path.exists(dst):
        raise SystemExit('ffmpeg re-encode failed:\n' + (proc.stderr or '')[-2000:])

    subprocess.run([ffmpeg, '-y', '-ss', str(args.poster_at), '-i', dst,
                    '-frames:v', '1', '-q:v', '2', poster],
                   capture_output=True, encoding='utf-8', errors='replace')

    print(json.dumps({
        'source': src_info,
        'source_bytes': os.path.getsize(args.input),
        'video': dst, 'video_bytes': os.path.getsize(dst),
        'target': probe(ffmpeg, dst),
        'poster': poster if os.path.exists(poster) else None,
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()