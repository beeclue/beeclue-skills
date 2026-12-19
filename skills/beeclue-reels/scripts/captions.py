"""Convert timed words to draft SRT, or audit an existing SRT."""
import argparse
import json
import re
import textwrap
from pathlib import Path


def stamp(ms):
    m, ms = divmod(ms, 60000)
    h, m = divmod(m, 60)
    return f'{h:02}:{m:02}:{ms//1000:02},{ms%1000:03}'


def millis(s):
    if not re.fullmatch(r'\d{2,}:[0-5]\d:[0-5]\d,\d{3}', s):
        raise ValueError('Invalid timestamp '+s)
    h,m,s,t = map(int, re.split('[:,]', s))
    return ((h*60+m)*60+s)*1000+t


def read(path):
    for i, block in enumerate(re.split(r'\n\s*\n',path.read_text(encoding='utf-8-sig').strip()),1):
        number, span, words = block.split('\n',2)
        if int(number) != i:
            raise ValueError(f'cue sequence at {i}')
        a,b = span.split(' --> ')
        yield millis(a), millis(b), words


def audit(cues, duration=None):
    previous = 0
    warnings = []
    if not cues:
        raise ValueError('empty captions')
    for i,(a,b,words) in enumerate(cues,1):
        if a < previous or b <= a or not words.strip() or (duration is not None and b > round(duration*1000)):
            raise ValueError(f'cue {i}: empty, overlap or out of bounds')
        lines = words.splitlines()
        if len(lines)>2 or max(map(len,lines))>28:
            warnings.append(f'{i}: wrap')
        if b-a<700 or len(words)*1000>20*(b-a):
            warnings.append(f'{i}: reading time')
        previous=b
    return warnings


def group(rows):
    line = ''
    last = 0
    wrap = lambda text: textwrap.fill(text,28,break_long_words=False,break_on_hyphens=False)
    for row in rows:
        a,b = (round(float(row[k])*1000) for k in ('start','end'))
        word = row['text'].strip()
        if a<last or b<=a or not word or '\n' in word:
            raise ValueError('bad word timing or text')
        if line and (a-last>350 or len(line.split())>=5 or line.endswith(('.','?','!','।'))
                     or wrap(line+' '+word).count('\n')>1):
            yield start,last,wrap(line)
            line=''
        if not line:
            start=a
        line=(line+' '+word).strip()
        last=b
    if line:
        yield start,last,wrap(line)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('--out', type=Path)
    p.add_argument('--duration',type=float)
    args=p.parse_args()
    try:
        cues=list(group(json.loads(args.source.read_text(encoding='utf8'))) if args.out else read(args.source))
        warnings=audit(cues,args.duration)
        if args.out:
            with args.out.open('x',encoding='utf8') as f:
                for i,(a,b,line) in enumerate(cues,1):
                    f.write(f'{i}\n{stamp(a)} --> {stamp(b)}\n{line}\n\n')
        print(json.dumps(dict(cues=len(cues),review=warnings)))
    except (ValueError,KeyError,OSError,TypeError) as e:
        p.error(str(e))


if __name__=='__main__':
    main()
