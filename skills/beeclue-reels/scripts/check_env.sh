#!/bin/sh
set -eu
status=0
for tool in "${PYTHON:-python3}" ffmpeg ffprobe; do
  command -v "$tool" || { echo "Missing $tool" >&2; status=1; }
done
"${PYTHON:-python3}" -c 'import sys; print(sys.version.split()[0]); assert sys.version_info >= (3,9)' || status=1
export HF_TELEMETRY_DISABLED=1
if command -v "${HF_BIN:-hyperframes}" >/dev/null; then
  "${HF_BIN:-hyperframes}" --version || status=1
else
  echo 'HyperFrames unavailable. Set HF_BIN for rendering.'
  if [ "${1:-}" = --render ]; then status=1; fi
fi
if [ "${1:-}" = --render ]; then shift; fi
if [ "${1:-}" = --voice ]; then
  shift
  "${PYTHON:-python3}" "$(dirname "$0")/voice_gate.py" "$@" || status=1
fi
exit "$status"
