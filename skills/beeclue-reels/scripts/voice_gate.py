"""Offline preflight for one Reel. No stored approvals or API calls."""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', choices=['auto','elevenlabs','local','recording','silent'], default='auto')
    parser.add_argument('--require', action='append', default=[], metavar='ENV_NAME')
    parser.add_argument('--voice', action='append', default=[], metavar='ROLE=VOICE')
    parser.add_argument('--role', action='append', default=[])
    parser.add_argument('--approve-local-once', action='store_true')
    parser.add_argument('--say', nargs=2, metavar=('TEXT_FILE','OUTPUT_AIFF'))
    args = parser.parse_args()
    def present(name):
        return bool(os.environ.get(name,'').strip())
    if any(not re.fullmatch('[A-Z_][A-Z0-9_]*',name) for name in args.require):
        parser.error('Expected environment variable names only')
    key = next((k for k in ('ELEVEN_LABS_API_KEY','ELEVENLABS_API_KEY') if present(k)),None)
    mode = 'elevenlabs' if args.mode=='auto' else args.mode
    missing = sorted(set(k for k in args.require if not present(k)))
    roles = args.role or ['narrator']
    cast = {}
    for pair in args.voice:
        role, sep, voice = pair.partition('=')
        if not sep or role not in roles or role in cast or not voice.strip():
            parser.error('Provide one ROLE=VOICE for each declared role')
        cast[role] = voice.strip()
    if mode=='elevenlabs' and not key:
        missing.append('ELEVEN_LABS_API_KEY (or ELEVENLABS_API_KEY)')
    issues = []
    if mode=='elevenlabs' and not key:
        issues.append('Set the key in your environment, supply audio, or explicitly approve local speech for this Reel.')
    elif mode in ('elevenlabs','local') and set(roles)!=set(cast):
        issues.append('Ask for a voice for each unassigned role on this Reel.')
    if mode=='local' and not args.approve_local_once:
        issues.append('Manual local voice override required for this Reel.')
    if args.say and (mode!='local' or len(cast)!=1):
        issues.append('Local synthesis requires local mode with one voice.')
    if args.say and not shutil.which('say'):
        issues.append('macOS say unavailable.')
    ready = not (missing or issues)
    print(json.dumps(dict(ready=ready,mode=mode,elevenlabs_env=key,missing=missing,
                          unassigned=[r for r in roles if r not in cast] if mode in ('local','elevenlabs') else [],
                          actions=issues)))
    if not ready:
        return 1
    if args.say:
        src,dest = map(Path,args.say)
        if dest.suffix.lower()!='.aiff' or dest.exists() or not src.is_file():
            parser.error('Use a readable text file and a new .aiff destination')
        subprocess.run(['say','-v',next(iter(cast.values())),'-f',str(src.resolve()),'-o',str(dest.resolve())], check=True)
    return 0


if __name__=='__main__':
    sys.exit(main())
