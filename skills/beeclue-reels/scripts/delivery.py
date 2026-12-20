"""Build private platform packages after QC. No publishing or account actions."""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from qc import digest, probe


def prepare(manifest,dest):
    data=json.loads(manifest.read_text())
    if any(token in json.dumps(data) for token in ('[TODO]','[OPEN]','[CONFIRM]','{{')):
        raise ValueError('Resolve all placeholders')
    def source(k):
        return manifest.parent/data[k]
    video=source('video')
    report=json.loads(source('qc').read_text())
    sha=digest(video)
    if report['sha256']!=sha or not report['ok'] or report['errors']:
        raise ValueError('Failed or stale QC')
    cover=probe(source('cover'))['streams'][0]
    if [cover['width'],cover['height']]!=report['size'] or cover['codec_name'] not in ('png','mjpeg'):
        raise ValueError('Cover format or size')
    if not source('credits').read_text().strip() or not data['platforms']:
        raise ValueError('Missing credits or platforms')
    history=json.loads(source('history').read_text())
    if not isinstance(history,list):
        raise ValueError('Expected a list of post records')
    if dest.exists():
        raise ValueError('Choose a new output directory')
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        stage=Path(temp)/'delivery'
        for platform,item in data['platforms'].items():
            if platform not in ('instagram','shorts','tiktok'):
                raise ValueError('Unknown destination')
            account=item['account'].strip()
            caption=item['caption'].strip()
            if not account or not caption or not item['location'].strip() or type(item['ai_label'])!=bool:
                raise ValueError('Missing account, copy, location or AI decision')
            if data['ai_required'] and not item['ai_label']:
                raise ValueError('AI label required')
            tags=[word for word in caption.split() if word.startswith('#') and len(word)>1]
            if not tags or any(x not in caption for x in data['required']):
                raise ValueError('Check hashtags and credits')
            if platform=='shorts' and not item.get('title','').strip():
                raise ValueError('Missing Shorts title')
            for post in history:
                if post['platform']==platform and post['account'].strip().lower().lstrip('@')==account.lower().lstrip('@'):
                    if post['sha256']==sha or post['slug']==data['slug'] or post.get('caption','').strip()==caption:
                        raise ValueError('Possible duplicate on '+platform)
            folder=stage/platform
            folder.mkdir(parents=True)
            cmd=[sys.executable,str(Path(__file__).with_name('verify_release.py')),str(video),
                 str(source('qc')),str(source('cover')),str(folder/'caption.txt'),
                 str(source('credits')),str(source('record'))]
            (folder/'caption.txt').write_text(caption)
            if data.get('srt'):
                cmd+=['--srt',str(source('srt'))]
                shutil.copyfile(source('srt'),folder/'captions.srt')
            elif data.get('silent') is True:
                cmd+=['--no-speech']
            else:
                raise ValueError('Supply captions or declare silent')
            check=subprocess.run(cmd,capture_output=True,text=True)
            if check.returncode:
                raise ValueError('Release checks failed '+check.stdout[:500])
            for k in ('video','cover','credits'):
                shutil.copyfile(source(k),folder/(k+source(k).suffix))
            notes=dict(platform=platform,account=account,slug=data['slug'],sha256=sha,
                       ai_label=item['ai_label'],location=item['location'],title=item.get('title'),
                       review=json.loads(check.stdout),published=False,
                       remaining=['Check live profile for duplicates','Verify layout, identity, AI and location in composer','Get publication authorization'])
            (folder/'preflight.json').write_text(json.dumps(notes,indent=2))
        stage.rename(dest)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('manifest',type=Path)
    p.add_argument('destination',type=Path)
    args=p.parse_args()
    try:
        prepare(args.manifest.resolve(),args.destination.resolve())
    except (KeyError,OSError,ValueError,TypeError,subprocess.SubprocessError) as e:
        sys.exit(str(e))
