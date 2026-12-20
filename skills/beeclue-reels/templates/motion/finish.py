"""Master a fresh vertical cut. Input must include audio. Optional single separate ending."""
import argparse
import json
import subprocess
from pathlib import Path

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('video',type=Path)
parser.add_argument('out',type=Path)
parser.add_argument('--ending',type=Path)
args=parser.parse_args()
if args.out.exists() or args.out.suffix!='.mp4':
    parser.error('Choose a fresh MP4 output')
inputs=[]
filters=[]
size=None
for i,file in enumerate([args.video]+([args.ending] if args.ending else [])):
    inputs+=['-i',str(file.resolve())]
    streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(file.resolve())]))['streams']
    video=next(s for s in streams if s['codec_type']=='video')
    spec=(video['width'],video['height'],video['avg_frame_rate'])
    if (size and size!=spec) or not any(s['codec_type']=='audio' for s in streams):
        parser.error('Require matching frame rates, dimensions and audio')
    size=spec
    filters.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=duration={video["duration"]},asetpts=N/SR/TB[a{i}]')
if args.ending:
    filters.append('[0:v][a0][1:v][a1]concat=n=2:v=1:a=1[v][mix]')
    v=['-map','[v]','-c:v','libx264','-crf','16','-pix_fmt','yuv420p']
else:
    v=['-map','0:v:0','-c:v','copy']
mix='[mix]' if args.ending else '[a0]'
def run(graph,output):
    return subprocess.run(['ffmpeg','-nostdin','-n',*inputs,'-filter_complex',';'.join(filters+[mix+graph+'[a]']),*v,'-map','[a]',*output],capture_output=True,text=True)
measure=run('loudnorm=I=-14:TP=-1.6:LRA=11:print_format=json',['-f','null','-'])
if measure.returncode:raise SystemExit(measure.stderr[-700:])
s=measure.stderr
m=json.loads(s[s.rindex('{'):s.rindex('}')+1])
graph='loudnorm=I=-14:TP=-1.6:LRA=11:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}:linear=true,aresample=48000'.format(**m)
result=run(graph,['-c:a','aac','-b:a','256k','-movflags','faststart',str(args.out.resolve())])
if result.returncode:raise SystemExit(result.stderr[-700:])
