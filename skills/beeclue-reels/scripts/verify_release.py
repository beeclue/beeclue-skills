"""Check local package integrity. Never publishes or approves a release."""
import argparse
import json
import re
from pathlib import Path
from captions import audit, read
from qc import digest, probe

p = argparse.ArgumentParser(description=__doc__)
for key in ('video','report','cover','copy','credits','record'):
    p.add_argument(key, type=Path)
g=p.add_mutually_exclusive_group(required=True)
g.add_argument('--srt',type=Path)
g.add_argument('--no-speech',action='store_true')
p.add_argument('--required',action='append',default=[],help='required phrase in social copy')
p.add_argument('--exclude',action='append',default=[],help='forbidden public text')
p.add_argument('--timeline',type=Path,help='JSON array of {kind,start,end} in seconds')
p.add_argument('--outros',type=int,choices=[0,1])
args=p.parse_args()
if args.outros is not None and not args.timeline:
    p.error('--outros requires --timeline')
errors, review = [], []
try:
    report=json.loads(args.report.read_text())
    if report['sha256']!=digest(args.video) or report['ok'] is not True or report['errors']:
        errors.append('QC failed or report for a different video')
    review.extend(report['review'])
    c=probe(args.cover)['streams'][0]
    if c['codec_name'] not in ('png','mjpeg') or [c['width'],c['height']] != report['size']:
        errors.append('cover encoding or dimensions')
    if args.timeline:
        clips=json.loads(args.timeline.read_text())
        if not isinstance(clips,list) or not clips:
            raise ValueError('empty timeline')
        for clip in clips:
            if not 0 <= clip['start'] < clip['end'] <= report['seconds']+.05:
                errors.append('clip outside master')
        endings=[clip for clip in clips if clip['kind']=='outro']
        if len(endings)>1 or (args.outros is not None and len(endings)!=args.outros):
            errors.append('outro count')
        if endings and abs(endings[-1]['end']-report['seconds'])>.1:
            errors.append('misplaced outro')
    public=[]
    for path in (args.copy,args.credits,args.record):
        txt=path.read_text(encoding='utf8').strip()
        if not txt or re.search(r'\[(CONFIRM|TODO|TBD|OPEN)[^\]]*\]|\{\{[^}]+\}\}',txt,re.I):
            errors.append(f'empty or unresolved {path.name}')
        if path!=args.record:
            public.append(txt)
    if args.srt:
        cues=list(read(args.srt))
        review.extend(audit(cues,report['seconds']))
        public.extend(row[2] for row in cues)
    for phrase in args.required:
        if phrase.casefold() not in public[0].casefold():
            errors.append('missing required phrase '+phrase)
    for term in args.exclude:
        if term.casefold() in '\n'.join(public).casefold():
            errors.append('forbidden phrase '+term)
except (ValueError,KeyError,IndexError,OSError,TypeError) as exc:
    errors.append(str(exc))
print(json.dumps(dict(package_ok=not errors,errors=errors,review=review,
                      manual_checks=['rights','identity','outro count','caption sync',
                                     'cover crops','full playback','creative approval']),indent=2))
raise SystemExit(int(bool(errors)))
