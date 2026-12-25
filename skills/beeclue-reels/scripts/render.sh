#!/bin/sh
set -eu
[ "$#" = 3 ] || { echo 'Usage: render.sh PROJECT NEW.mp4 FPS' >&2; exit 2; }
[ -f "$1/index.html" ] && [ ! -e "$2" ] && [ ! -L "$2" ] || { echo 'Missing index.html or output already exists' >&2; exit 2; }
case "$2" in *.mp4) ;; *) exit 2;; esac
spec=${REEL_SPEC:-"$1/reel.json"}
"${PYTHON:-python3}" -B "$(dirname "$0")/editorial.py" check "$spec" --review "${REEL_REVIEW:-$(dirname "$spec")/editorial.json}"
export HF_TELEMETRY_DISABLED=1
sh "$(dirname "$0")/check_env.sh" --render
hf=${HF_BIN:-hyperframes}
"$hf" check "$1"
"$hf" render "$1" --fps "$3" -o "$2"
ffprobe -v error -show_entries stream=codec_name,width,height,duration "$2"
