# Local commands
Complete [editorial review](../references/editorial.md) before speech or rendering, including external tools. Provide --spec "$SPEC" to voices.py for takes and auditions.

For Remotion and automatic routing follow the [motion workflow](../references/motion.md). These shell commands below cover existing HyperFrames projects.

Run from the skill folder with absolute project paths and a new output directory. Python 3.9+ standard library, FFmpeg and ffprobe on PATH. Specify a trusted installed HyperFrames executable for rendering (tested with 0.10.43). No automatic installs. Render only trusted projects. For offline work check all HTML, scripts, fonts and assets are local and the browser is already cached. External tools and compositions can access the network.

```sh
export HF_BIN=/absolute/path/to/hyperframes
sh scripts/check_env.sh --render
REEL_SPEC="$SPEC" sh scripts/render.sh "$PROJECT" "$OUT/master.mp4" 60
python3 scripts/captions.py "$PROJECT/words.json" --out "$OUT/subs.srt"
python3 scripts/captions.py "$OUT/subs.srt" --duration 78
python3 scripts/qc.py "$OUT/master.mp4" --fps 60 --duration 78 > "$OUT/qc.json"
python3 scripts/contact_sheet.py "$OUT/master.mp4" "$OUT/sheet.jpg"
python3 scripts/verify_release.py "$OUT/master.mp4" "$OUT/qc.json" "$OUT/cover.jpg" "$OUT/copy.md" "$OUT/credits.txt" "$OUT/record.md" --srt "$OUT/subs.srt"
```

Use actual timing and fps. Render wraps check and render for an existing index.html. It does not author scenes, append an outro, master stems or burn captions. Bind edited cues in the composition before the final render. For existing exports start with QC.

Word input is a UTF-8 JSON array such as [{"text":"Hello","start":0.1,"end":0.9}] in seconds. Supply spacing-ready tokens or phrases. Warnings flag short or dense cues and wrapping. Exact overlaps and out-of-range cues fail. No transcription service is called.

QC decodes video, checks average fps, dimensions, codec, pixel format, audio rate, duration and encoded loudness. Use --size W H, --rate, --lufs, --peak, --tolerance and --silent (allow absent audio). Use --box L T R B for the 12-tile sheet in 1080×1920 design coordinates. Inspect the actual first and last frames separately. A scan may miss short defects.

Verifier requires a matching QC hash, same-size JPEG/PNG cover, social copy, credits, completed review record and SRT or --no-speech. Use --required for copy phrases and --exclude for disallowed public text, repeat as needed. Keep [OPEN] until a field is resolved or explained. Zero exit means automated checks passed only. Inspect review entries with [quality control](../references/quality-control.md). Never infer rights, visual logo count, transcript accuracy or publication approval from these checks.

QC checks packet presentation intervals for constant cadence. For a source timeline export use --timeline clips.json --outros 1 (or 0) on verify_release.py. Input is an array of objects such as [{"kind":"outro","start":16,"end":20}] in seconds. This checks the declared number and end placement. Confirm the actual picture separately.

## Per-Reel voice check

Run [voice selection](../references/voice.md) before speech synthesis. The first command intentionally returns 1 while awaiting a choice. Additional services must be declared with repeated --require flags. No keys are sent or checked remotely.

```sh
python3 scripts/voice_gate.py --role host --role guest
python3 scripts/voice_gate.py --mode elevenlabs --role host --role guest --voice host="$HOST_ID" --voice guest="$GUEST_ID"
python3 scripts/voice_gate.py --mode silent
# Only after explicit local approval for this Reel, using an installed macOS voice
python3 scripts/voice_gate.py --mode local --approve-local-once --voice narrator="$LOCAL_VOICE" --spec "$SPEC" --say script.txt narration.aiff
```
For a combined dependency and casting check run sh scripts/check_env.sh --render --voice followed by the same voice arguments.

See [studio commands](../references/studio.md) for casting, production checks and delivery. Run python3 -B eval/studio.py and node eval/visibility.mjs with Three.js installed for offline regressions.

## Per-Reel choice

Run node templates/motion/choose.mjs --list from the skill root, then pass a selection JSON instead of --list. See [renderer selection](../references/renderers.md). The legacy check_env.sh --render flag checks HyperFrames only.

Use a Python environment with kokoro_onnx and NumPy. Set KOKORO_MODEL and KOKORO_VOICES to the ONNX and voice bank paths or install kokoro-v1.0.onnx and voices-v1.0.bin under ~/.faceless-shorts/kokoro. Follow [casting](../references/voice.md) before using the chosen ID.

```sh
python3 scripts/voices.py list --engine kokoro
python3 scripts/voice_gate.py --mode kokoro --approve-local-once --voice narrator="$CHOSEN_ID"
```
