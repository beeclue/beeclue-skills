"""Offline story comparisons, character continuity, lip cues and measured outcomes."""
import argparse
import csv
import json
import math
import sys
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text())


def compare(plan, history):
    hooks = plan['hooks']
    if len(hooks)!=3:
        raise ValueError('Provide three hooks')
    ranking = []
    for hook in hooks:
        scores = [hook[k] for k in ('curiosity','clarity','visual')]
        if any(type(n)!=int or not 0<=n<=5 for n in scores) or not hook['reason'].strip():
            raise ValueError('Score each criterion 0–5 with a reason')
        ranking.append(dict(hook=hook['line'],points=sum(scores),reason=hook['reason']))
    matches, drift = [], []
    for old in history:
        fields = {}
        for k in ('setting','mechanism','joke','camera','beats'):
            a,b = plan[k],old[k]
            if not a or not b:
                raise ValueError('Missing story field '+k)
            if isinstance(a,str):
                a,b = a.lower().split(),b.lower().split()
            fields[k]=round(SequenceMatcher(None,a,b,autojunk=False).ratio(),3)
        matches.append(dict(title=old['title'],similarity=fields,
                            review=[k for k,n in fields.items() if n>=.75]))
    for name,role in plan['cast'].items():
        baseline = plan['approved_cast'].get(name)
        if not baseline:
            drift.append([name,'new character'])
        else:
            for key in ('appearance','personality','motion','voice'):
                if role[key]!=baseline[key]:
                    drift.append([name,key])
    return dict(ranking=sorted(ranking,key=lambda x:-x['points']),history=matches,changes=drift)


def lips(words,tracks,lines,fps,visibility,offscreen=None):
    if fps<=0 or not words or not lines:
        raise ValueError('Missing timing data')
    flags=[]
    unknown=set()
    excluded=0
    for word in words:
        a,b=word['start'],word['end']
        speakers=[role for role,start,end in lines if start<=a<end]
        if len(speakers)!=1 or b<=a:
            flags.append([a,'ambiguous or invalid cue'])
            continue
        role=speakers[0]
        if any(x<=a and b<=y for x,y in (offscreen or {}).get(role,[])):
            excluded+=1
            continue
        lo,hi=int(a*fps),math.ceil(b*fps)
        track=tracks.get(role,[])
        if lo<0 or hi>len(track):
            flags.append([a,role,'missing rig frames'])
            continue
        if b-a>=.16 and max(frame[0] for frame in track[lo:hi])<.08:
            flags.append([a,role,'little mouth movement'])
        # Compare the first distinct onset after a pause against the rig.
        if lo and b-a>=.16 and not any(f[0]>.08 for f in track[max(0,lo-int(.12*fps)):lo]):
            onset=next((i for i in range(lo,hi) if track[i][0]>.08),None)
            if onset is not None and onset/fps-a>.12:
                flags.append([a,role,'late mouth onset'])
        if role not in visibility:
            unknown.add(role)
        elif not any(x<=a and b<=y for x,y in visibility[role]):
            flags.append([a,role,'mouth outside visible interval'])
    return dict(review=flags,visibility_unverified=sorted(unknown),words=len(words),offscreen_words=excluded)


def learn(rows,metric):
    groups=defaultdict(list)
    for row in rows:
        if not row.get(metric) or not row.get('reach'):
            continue
        reach,value=int(row['reach']),int(row[metric])
        if min(reach,value)<0:
            raise ValueError('Negative count')
        if not reach:
            continue
        key=tuple(row[k].strip() for k in ('platform','distribution','topic','window_hours','duration_band'))
        if not all(key) or not row['source'].strip():
            raise ValueError('Missing comparison context')
        groups[key].append(dict(title=row['slug'],hook=row['hook'],value=value,reach=reach,
                                per_reached=round(value/reach,6),source=row['source']))
    return [dict(group=k,metric=metric,observations=sorted(v,key=lambda x:-x['per_reached']),
                 interpretation='baseline only' if len({r['title'] for r in v})<2 else 'descriptive only, test one hook change')
            for k,v in groups.items()]


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['story','lips','learn'])
    p.add_argument('input',type=Path)
    p.add_argument('--metric',choices=['saves','shares','enquiries'],default='saves')
    args=p.parse_args()
    if args.mode=='learn':
        with args.input.open(newline='') as f:
            result=learn(csv.DictReader(f),args.metric)
    else:
        data=read(args.input)
        if args.mode=='story':
            result=compare(data,data['history'])
        else:
            result=lips(read(args.input.parent/data['words']),read(args.input.parent/data['tracks']),
                        data['lines'],data['fps'],data.get('visible',{}),data.get('offscreen',{}))
    print(json.dumps(result,indent=2))
