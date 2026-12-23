"""Offline CLI regressions using generated media in a fresh directory."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
scripts = root/'scripts'
os.environ['PYTHONDONTWRITEBYTECODE']='1'


def run(*args, success=True):
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode != (0 if success else 1):
        raise RuntimeError((args, result.returncode, result.stderr, result.stdout[:250]))
    return result.stdout


def cli(name,*args,**kwargs):
    return run(sys.executable,scripts/(name+'.py'),*args,**kwargs)


def test():
    for file in root.rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)',file.read_text()):
            if target.startswith('https://'):
                continue  # offline test checks local resources
            assert (file.parent/target).is_file(),target
    required = {'comedy', 'creative-diversity', 'onboard', 'pitch', 'product', 'review', 'service'}
    present = {p.stem for p in (root/'eval/scenarios').glob('*.md') if p.read_text().strip()}
    assert required <= present, required - present
    run('sh',scripts/'check_env.sh')
    for shell in scripts.glob('*.sh'):
        run('sh','-n',shell)
    print('PASS links, scenarios and dependencies')
    words=Path('words.json')
    words.write_text(json.dumps([dict(text='Hello',start=.05,end=.6),
                                 dict(text='दुनिया',start=.6,end=1.3)]))
    cli('captions',words,'--out','test.srt')
    assert 'दुनिया' in Path('test.srt').read_text()
    assert json.loads(cli('captions','test.srt'))['cues']==1
    for text in ['1\n00:00:00,000 --> 00:00:01,000\na\n\n2\n00:00:00,900 --> 00:00:01,200\nb',
                 '1\n00:00:00,300 --> 00:00:02,300\nx']:
        Path('bad.srt').write_text(text)
        result=subprocess.run([sys.executable,scripts/'captions.py','bad.srt','--duration','2'],
                              capture_output=True,text=True)
        assert result.returncode==2 and 'out of bounds' in result.stderr
    print('PASS Unicode, overlap and duration')
    ff=['ffmpeg','-v','error','-nostdin','-n']
    run(*ff,'-f','lavfi','-i','testsrc2=size=180x320:rate=30:duration=2',
        '-f','lavfi','-i','sine=frequency=440:sample_rate=48000:duration=2',
        '-af','volume=8dB','-c:a','aac','-c:v','libx264','master.mp4')
    opts=['--size','180','320','--duration','2']
    raw=cli('qc','master.mp4',*opts)
    assert json.loads(raw)['ok']
    Path('report.json').write_text(raw)
    bad=json.loads(cli('qc','master.mp4','--fps','60','--peak','-30',success=False))
    assert {'dimensions','fps','peak'}.issubset(bad['errors'])
    run(*ff,'-i','master.mp4','-an','-c:v','copy','mute.mp4')
    assert 'missing audio' in json.loads(cli('qc','mute.mp4',*opts,success=False))['errors']
    cli('qc','mute.mp4',*opts,'--silent')
    cli('contact_sheet','master.mp4','sheet.jpg')
    run(*ff,'-i','master.mp4','-frames:v','1','cover.png')
    print('PASS encoded audio, silence policy, size, speed, peak and sheet')
    for name in ['social','rights','record']:
        Path(name).write_text('Test fixture '+name)
    package=['master.mp4','report.json','cover.png','social','rights','record','--srt','test.srt']
    cli('verify_release',*package,'--required','fixture')
    for flags in [['--required','absent'],['--exclude','fixture']]:
        cli('verify_release',*package,*flags,success=False)
    cli('verify_release','mute.mp4',*package[1:],success=False)
    for count in range(3):
        Path('clips.json').write_text(json.dumps([dict(kind='story',start=0,end=1)]+
                                                 [dict(kind='outro',start=1,end=2)]*count))
        cli('verify_release',*package,'--timeline','clips.json','--outros','1',success=count==1)
    Path('record').write_text('[OPEN]')
    cli('verify_release',*package,success=False)
    print('PASS release, forbidden terms, missing credits phrase, stale report, endings and placeholders')


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as folder:
        os.chdir(folder)
        try:
            test()
        finally:
            os.chdir(root)
