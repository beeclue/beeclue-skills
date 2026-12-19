"""Sample a vertical edit, drawing the customer safe box on each tile."""
import argparse
import subprocess
from pathlib import Path
from qc import probe

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('video', type=Path)
p.add_argument('output', type=Path)
p.add_argument('--box', nargs=4, type=int, default=[60,250,940,1500],
               help='left top right bottom in 1080x1920 design pixels')
args = p.parse_args()
duration = float(probe(args.video)['format']['duration'])
l,t,r,b = args.box
if not (0 <= l < r <= 1080 and 0 <= t < b <= 1920 and duration > 0):
    p.error('invalid safe box or duration')
vf = (f'fps=12/{duration}:round=up,scale=270:480,'
      f'drawbox={l//4}:{t//4}:{(r-l)//4}:{(b-t)//4}:cyan@0.8:2,tile=4x3')
subprocess.run(['ffmpeg','-v','error','-nostdin','-n','-i',str(args.video.resolve()),
                '-vf',vf,'-frames:v','1','-q:v','2',str(args.output.resolve())],check=True)
if not args.output.is_file():
    raise SystemExit('No sheet produced')
