"""Exercise both executable provider interfaces with offline fixture files."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

if sys.argv[1]=='fixture':
    req=json.load(sys.stdin)
    if 'image' in req and not Path(req['image']).is_file():
        raise SystemExit('missing image input')
    shutil.copyfile(sys.argv[2],req['output'])
else:
    audio,art,clip=map(Path,sys.argv[1:])
    here=Path(__file__).resolve()
    config=json.loads((here.parents[1]/'config.json').read_text())
    config.update(width=640,height=360,seconds=3)
    for kind,file in [('image',art),('animation',clip)]:
        config[kind+'_command']=[sys.executable,str(here),'fixture',str(file.resolve())]
    with tempfile.TemporaryDirectory() as folder:
        base=Path(folder)
        settings=base/'config.json'
        settings.write_text(json.dumps(config))
        cmd=[sys.executable,str(here.parents[1]/'scripts/video.py'),'render',str(audio),
             '--style','painting','--prompt','fixture','--config',str(settings),'--output',folder,'--seamless']
        subprocess.run(cmd,check=True)
        report=json.loads(next(base.glob('*/metadata/project.json')).read_text())
        assert report['qc']['audio_identical'] and report['motion']=='adapter'
        subprocess.run(cmd[:-1],check=True)
        reverse=next(base.glob('*-2/animation/animation-clip.mp4'))
        frames=subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',str(reverse)])
        assert int(frames)==178, frames
