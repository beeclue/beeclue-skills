"""Attach supplied per-call token deltas to a single build after review."""
from compact import usage
import argparse,json
from pathlib import Path
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('calls',type=Path)
    a=p.parse_args()
    summary=json.loads((a.folder/'summary.json').read_text())
    rows=[json.loads(s) for s in a.calls.read_text().splitlines() if s.strip()]
    totals=usage(rows)
    if not totals or not summary.get('video'): p.error('Need calls and a completed video build')
    report=dict(video=summary['video'],sha256=json.loads((a.folder/'qc.json').read_text())['sha256'],usage=totals)
    with (a.folder/'usage.json').open('x') as f: json.dump(report,f)
    print(json.dumps(report))
