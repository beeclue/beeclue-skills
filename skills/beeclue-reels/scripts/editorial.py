"""Check recorded editorial judgments before spending credits or rendering."""
import argparse, hashlib, json, re
from pathlib import Path

WEIGHTS=dict(clarity=25,hook=20,story=15,visuals=15,entertainment=10,retention=10,action=5)
CHECKS=('audience','one_lesson','no_prerequisites','every_scene','simpler_visual','retell')
BEATS=('familiar','curiosity','demonstration','connection','takeaway','engagement')
FLOOR=85

def fingerprint(spec):
    encoded=json.dumps(spec,sort_keys=True,separators=(',',':'),ensure_ascii=False)
    return hashlib.sha256(encoded.encode()).hexdigest()

def draft(spec):
    return dict(spec_sha256=fingerprint(spec),audience='',takeaway='',retell='',question='',action='',
                scene_purpose=['' for s in spec['scenes']],
                beats={k:None for k in BEATS} if spec.get('educational') else {},
                checks={k:dict(pass_check=None,evidence='') for k in CHECKS},
                scores={k:dict(points=None,reason='') for k in WEIGHTS},defer=[])

def filled(value):
    return isinstance(value,str) and bool(value.strip()) and value.strip().lower() not in (
        '[open]','tbd','todo','n/a','yes','ok','pass','...','none')

def assess(spec,r):
    issues=[]
    if r.get('spec_sha256')!=fingerprint(spec): issues.append('review is stale after a brief change')
    for name in ('audience','takeaway','retell','question','action'):
        if not filled(r.get(name)): issues.append(name)
    if len(re.split(r'[.!?]+\s+',str(r.get('takeaway','')).strip()))>1:
        issues.append('reduce takeaway to one sentence')
    n=len(spec['scenes'])
    purposes=r.get('scene_purpose',[])
    if not n or not isinstance(purposes,list) or len(purposes)!=n or not all(map(filled,purposes)):
        issues.append('give every scene a purpose')
    if type(spec.get('educational',False)) is not bool: issues.append('educational must be boolean')
    if spec.get('educational'):
        beats=[r.get('beats',{}).get(k) for k in BEATS]
        if not all(type(x) is int and 1<=x<=n for x in beats) or beats!=sorted(beats) or beats[-1]!=n:
            issues.append('map six ordered beats ending on the last story scene')
    for key in CHECKS:
        item=r.get('checks',{}).get(key,{})
        if item.get('pass_check') is not True or not filled(item.get('evidence')):
            issues.append('revise '+key)
    total=0
    for key,limit in WEIGHTS.items():
        row=r.get('scores',{}).get(key,{})
        points=row.get('points')
        if type(points) is not int or not 0<=points<=limit or not filled(row.get('reason')):
            issues.append('score '+key+' 0–'+str(limit)+' with a reason')
        else: total+=points
    if total<FLOOR: issues.append('revise before production')
    return dict(ready=not issues,score=total,minimum=FLOOR,issues=issues,spec_sha256=fingerprint(spec))

def verify(spec,path):
    if not path.is_file(): raise ValueError('Missing editorial review. Run editorial.py init, then complete the review.')
    result=assess(spec,json.loads(path.read_text()))
    if not result['ready']:
        raise ValueError('Editorial hold '+str(result['score'])+'/100: '+', '.join(result['issues']))
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['init','check'])
    p.add_argument('spec',type=Path)
    p.add_argument('--review',type=Path)
    args=p.parse_args()
    path=args.review or args.spec.with_name('editorial.json')
    spec=json.loads(args.spec.read_text())
    if args.action=='init':
        with path.open('x') as f: json.dump(draft(spec),f,indent=2,ensure_ascii=False)
        print(path)
    else:
        result=assess(spec,json.loads(path.read_text()))
        print(json.dumps(result,ensure_ascii=False))
        return int(not result['ready'])

if __name__=='__main__': raise SystemExit(main())
