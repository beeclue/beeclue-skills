"""Offline pricing and bounded context. No prompts, credentials or raw telemetry saved."""
import argparse, json, os, re
from decimal import Decimal
from pathlib import Path
from qc import digest

DEFAULT={'model':'gpt-6.3-astra','input':8,'cached_input':0.40,'output':40,'target':2.0,
         'source':'https://openai.com/index/introducing-gpt-6-3-astra/'}
FIELDS=('input','cached_input','output')

def require(ok,message):
    if not ok: raise ValueError(message)

def number(n):
    require(type(n) in (float,int) and 0<=n<float('inf'),'Invalid rate or target')
    return Decimal(str(n))

BANDS={'simple':(.50,1.),'animated':(1.,2.),'premium':(2.,3.),'showcase':None}

def rates(path=None,tier='animated'):
    require(tier in BANDS,'Choose simple, animated, premium or showcase')
    band=BANDS[tier]
    data=json.loads(path.read_text()) if path else DEFAULT.copy()
    require(isinstance(data.get('model'),str) and data['model'].strip(),'Missing pricing model')
    data['target']=data.get('target') if path and 'target' in data else (band[1] if band else None)
    if data['target'] is not None: number(data['target'])
    for k in FIELDS: number(data[k])
    if 'voice_usd_per_credit' in data: number(data['voice_usd_per_credit'])
    return dict({k:data[k] for k in (*FIELDS,'target','model','voice_usd_per_credit','source') if k in data},
                tier=tier,planning_range_usd=band)

def usage(rows):
    seen=set()
    totals=dict.fromkeys(FIELDS,0)
    for row in rows:
        key=row['id']
        require(isinstance(key,str) and key and key not in seen,'Duplicate or missing usage id')
        seen.add(key)
        for field in FIELDS:
            n=row[field]
            require(type(n) is int and n>=0,'Expected nonnegative token counts')
            totals[field]+=n
        require(row['cached_input']<=row['input'],'Cached input exceeds input')
    return dict(totals,calls=len(seen),total=totals['input']+totals['output']) if seen else None

def supplied(path,price):
    rows=[json.loads(s) for s in path.read_text().splitlines() if s.strip()]
    require(all(x.get('model',price['model'])==price['model'] for x in rows),'Use matching single-model rates')
    require(rows,'Empty usage file')
    return usage(rows)

def counters(path,expected):
    # Only the current turn. Never reconstruct or persist prompt contents.
    prev=None
    rows=[]
    model=None
    active=False
    end=None
    with path.open() as f:
        for line in f:
            if not any(x in line for x in ('"turn_context"','"token_count"','"user_message"','"response_item"')): continue
            try: event=json.loads(line)
            except json.JSONDecodeError: continue
            d=event.get('payload') or {}
            if event.get('type')=='turn_context':
                model=d.get('model')
            if (event.get('type')=='response_item' and d.get('role')=='user') or d.get('type')=='user_message':
                active=True
                rows=[]
                end=None
            if d.get('type')!='token_count' or not d.get('info'): continue
            info=d['info']
            now=info.get('total_token_usage')
            if not now: continue
            if active:
                if prev is None:
                    before=info.get('last_token_usage')
                    require(before and all(now[k+'_tokens']==before[k+'_tokens'] for k in FIELDS),'Missing starting counter')
                    prev=dict.fromkeys(now,0)
                change={k:now[k+'_tokens']-prev[k+'_tokens'] for k in FIELDS}
                if any(change.values()):
                    end=event['timestamp']
                    rows.append(dict(change,id=str(len(rows)),model=model))
            prev=now
    require(rows and all(x['model']==expected for x in rows),'Missing turn counters or pricing model mismatch')
    return usage(rows),end

def current(price):
    tid=os.getenv('CODEX_THREAD_ID','')
    require(re.fullmatch('[a-fA-F0-9-]{32,36}',tid),'Missing current thread ID')
    paths=list((Path.home()/'.codex/sessions').glob('*/*/*/*'+tid+'.jsonl'))
    require(len(paths)==1,'Current session telemetry unavailable')
    return counters(paths[0],price['model'])

def measure(a,price):
    if a.usage: return supplied(a.usage,price),'supplied deltas',None
    if a.meter:
        try:
            u,end=current(price)
            return u,'current turn through last available event',end
        except (OSError,ValueError,KeyError,TypeError):
            return None,'unavailable or incompatible counters',None
    return None,'unmetered',None

def report(u,p,voice,scope,end=None):
    r=dict(scope=scope,through=end,usage=u,rates_usd_per_million={k:p[k] for k in FIELDS},
           model=p['model'],target_usd=p['target'],narration=voice,estimated_usd=None,
           status='unknown',basis='API equivalent, not billed charges')
    r.update(tier=p.get('tier'),planning_range_usd=p.get('planning_range_usd'),advisory=True)
    if 'source' in p: r['pricing_source']=p['source']
    credits=voice.get('estimated_new_credits')
    v=None
    if credits==0: v=Decimal(0)
    elif credits is not None and 'voice_usd_per_credit' in p:
        v=number(credits)*number(p['voice_usd_per_credit'])
        r['voice_usd_per_credit']=p['voice_usd_per_credit']
    r['voice_usd']=float(v) if v is not None else None
    if not u:return r
    amounts={k:u[k] for k in FIELDS}
    amounts['input']-=amounts['cached_input']
    costs={k:number(amounts[k])*number(p[k])/1000000 for k in FIELDS}
    subtotal=sum(costs.values())
    if v is not None:r['estimated_usd']=float(subtotal+v)
    if p['target'] is None:
        r.update(uncached_input=amounts['input'],model_usd=float(subtotal),status='unbudgeted',
                 breakdown_usd={k:float(x) for k,x in costs.items()})
        return r
    target=number(p['target'])
    balance=target-subtotal-(v or 0)
    r.update(uncached_input=amounts['input'],model_usd=float(subtotal),
             breakdown_usd={k:float(x) for k,x in costs.items()},
             status='over' if balance<0 else 'unknown' if v is None else 'within',
             remaining_usd=float(balance) if v is not None else None)
    r['model_headroom_usd']=float(target-subtotal)
    if v is not None and p['output']:
        r['output_only_headroom']=max(0,int(balance*1000000/number(p['output'])))
    return r

def store(path,obj):
    with path.open('x') as f: json.dump(obj,f,ensure_ascii=False,indent=2)

def handoff(project,contexts):
    # Never inherit prior casting, approvals, private scripts or full conversation.
    recent=[]
    for path in contexts[-3:]:
        require(path.resolve().is_relative_to(project.resolve()),'Context outside project')
        x=json.loads(path.read_text())
        recent.append({k:' '.join(str(x[k]).split())[:130] for k in ('hook','fresh','engine') if k in x})
    return dict(project=str(project.resolve()),recent=recent,
        prompt='Use $beeclue-reels in this project for one new Reel. Read the current brief and profile. Treat recent ideas only as repetition checks. Confirm voice and budget for this title. Keep local. Topic: [fill in].')

def arguments(p):
    g=p.add_mutually_exclusive_group()
    g.add_argument('--usage',type=Path)
    g.add_argument('--meter',action='store_true')
    p.add_argument('--rates',type=Path)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['check','final','handoff'])
    p.add_argument('folder',nargs='?',type=Path)
    p.add_argument('--tier',choices=BANDS)
    p.add_argument('--forecast',type=int,nargs=3,metavar=('FRESH','CACHED','OUTPUT'))
    p.add_argument('--recent',type=Path,nargs='*',default=[])
    arguments(p)
    a=p.parse_args()
    if a.action=='handoff':
        if not a.folder or not a.folder.is_dir(): p.error('Specify the active project root')
        print(json.dumps(handoff(a.folder,a.recent),ensure_ascii=False))
        return
    tier=a.tier or 'animated'
    if a.action=='final' and a.folder:
        original=json.loads((a.folder/'cost.json').read_text())
        tier=original.get('tier') or tier
    price=rates(a.rates,tier)
    if a.action=='final' and a.folder and not a.rates and not original.get('tier'):
        price['target']=original['target_usd']
    u,scope,end=measure(a,price)
    if a.action=='check':
        if a.forecast:
            fresh,cached,out=a.forecast
            require(min(a.forecast)>=0,'Negative forecast')
            if (a.meter or a.usage) and not u: p.error('Cannot add a forecast to unknown usage')
            old=u or dict(input=0,cached_input=0,output=0,calls=0)
            u=dict(input=old['input']+fresh+cached,cached_input=old['cached_input']+cached,
                   output=old['output']+out,calls=old['calls'])
            u['total']=u['input']+u['output']
            scope='forecast including any supplied usage'
        r=report(u,price,dict(mode='model only',estimated_new_credits=0),scope,end)
        print(json.dumps({k:r.get(k) for k in ('scope','model_usd','remaining_usd','status','through')}))
        return
    if a.forecast: p.error('Forecast only available for check')
    if not a.folder or not u: p.error('Need a build and scoped measurements')
    root=a.folder
    original=json.loads((root/'cost.json').read_text())
    require(original['model']==price['model'] and original['rates_usd_per_million']=={k:price[k] for k in FIELDS}
            and original['target_usd']==price['target'],'Use original model, rates and target')
    if original.get('usage'):
        require(all(u[k]>=original['usage'][k] for k in (*FIELDS,'calls')),'Final scope omits earlier usage')
    video=root/original['video']
    require(video.resolve().is_relative_to(root.resolve()) and digest(video)==original['sha256'],'Video changed')
    r=report(u,price,original['narration'],scope,end)
    r.update(video=video.name,sha256=original['sha256'])
    store(root/'cost-final.json',r)
    print(json.dumps({k:r[k] for k in ('model_usd','estimated_usd','status','through')}))

if __name__=='__main__': main()
