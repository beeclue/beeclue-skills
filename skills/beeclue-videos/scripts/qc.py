"""Inspect local MP4 streams and decode the complete export."""
import argparse
import hashlib
import json
import math
import re
import subprocess
from fractions import Fraction
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1048576), b''):
            h.update(block)
    return h.hexdigest()


def probe(path):
    return json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json',
        str(Path(path).resolve())]))


def inspect(p):
    data = probe(p.video)
    streams = data['streams']
    errors, review = [], []
    v = next((s for s in streams if s['codec_type'] == 'video'), {})
    a = next((s for s in streams if s['codec_type'] == 'audio'), {})
    seconds = float(data['format'].get('duration', 0))
    fps = v.get('avg_frame_rate', '0/1')
    if not seconds > 0 or (p.duration and abs(seconds-p.duration) > .12):
        errors.append('duration')
    if [v.get(k) for k in ('width', 'height')] != p.size:
        errors.append('dimensions')
    if fps == '0/0' or abs(float(Fraction(fps))-float(Fraction(p.fps))) > .005:
        errors.append('fps')
    if v.get('codec_name') != 'h264' or v.get('pix_fmt') != 'yuv420p':
        errors.append('video encoding')
    if not a and not p.silent:
        errors.append('missing audio')
    if a and (a['codec_name'] != 'mp3' or int(a['sample_rate']) != p.rate):
        errors.append('audio encoding')
    if a and abs(float(a.get('duration', seconds))-float(v.get('duration', seconds))) > .15:
        review.append('audio/video length mismatch')
    result = dict(sha256=digest(p.video), seconds=seconds, fps=fps,
                  size=[v.get('width'), v.get('height')], errors=errors, review=review)
    if v:
        # Inspect presentation order. Average fps alone can hide a skipped frame.
        timestamps = subprocess.check_output([
            'ffprobe','-v','error','-select_streams','v:0','-show_entries',
            'packet=pts_time','-of','csv=p=0',str(p.video.resolve())], text=True)
        pts = sorted(float(t.split(',')[0]) for t in timestamps.splitlines()
                     if t and t.split(',')[0] != 'N/A')
        target = float(Fraction(p.fps))
        if not pts:
            errors.append('missing timestamps')
        gaps = [round(b,5) for a,b in zip(pts,pts[1:]) if abs((b-a)*target-1)>.1]
        result['timing_anomalies'] = len(gaps)
        if gaps:
            errors.append('irregular frame cadence near '+str(gaps[:5]))
        cmd = ['ffmpeg','-nostdin','-hide_banner','-nostats','-xerror','-i',str(p.video.resolve()),
               '-map','0:v:0','-vf','blackdetect=d=0:pic_th=0.99:pix_th=0.02,scale=320:-2,freezedetect=d=1:n=-50dB']
        if a:
            cmd += ['-map','0:a:0','-af','silencedetect=n=-50dB:d=0.4']
        run = subprocess.run(cmd+['-f','null','-'], capture_output=True, text=True)
        if run.returncode:
            errors.append(run.stderr[-500:])
        review.extend(re.findall(r'(?:black_start:|lavfi\.freezedetect\.freeze_|silence_(?:start|end):).*',run.stderr))
    if any("black_start:" in item for item in review):
        errors.append("black frames")
    result["ok"] = not errors
    return result
