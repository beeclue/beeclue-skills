# Local production

Use the smallest input that expresses the idea. Keep each project's reel.json, trusted local assets and private .reel-cache outside public repositories. Start with [the example](../templates/reel.json). The CLI uses Python 3.9+, Pillow, FFmpeg and ffprobe. For generated visuals supply Node, HF_BIN pointing to installed HyperFrames and a local GSAP file. Run from the skill directory with absolute paths.

Choose tier (simple, animated, premium, showcase) and set educational to true for lessons. Complete the [editorial review](editorial.md) before preview or production. Plan alone is available without review. Add --review PATH when using a separate review file.

    python3 -B scripts/compact.py "$SPEC" "$NEW" --plan
    python3 -B scripts/editorial.py init "$SPEC"
    # Complete the new draft in the project before checking it.
    python3 -B scripts/editorial.py check "$SPEC"
    python3 -B scripts/compact.py "$SPEC" "$PROOF" --preview
    # STOP. Show the board and wait for explicit approval before running the next command.
    python3 -B scripts/compact.py "$SPEC" "$CUT" --approved-preview "$PROOF/board.json" --brief

Each destination must be new. Plan validates and chooses the renderer. Preview samples ten frames without speech and writes board.png and board.json. See [approval](approval.md). Optional preview_times is a sorted array of ten story timestamps in seconds, or nine when an outro is attached. Use a new output path for each build. Pass --platform-check /path/to/trusted/check.py for the FFmpeg skill's Reels check. Respect required project checks. Never execute untrusted compositions. Review local assets for remote references. Never send a private brief to a provider.

## Creative choices

Record slug, hook, goal, fresh (what changes and why), format, fps and scenes with seconds on frame boundaries. Cover is a timestamp. Use one picture source.

- Generated HyperFrames scenes support title, sub, art (customer SVG, PNG, JPEG or WebP), motion (hold/pop/drop/slide/spin/zoom), camera (still/push/pull/pan), transition (cut/fade/wipe), and six-digit paper/ink/accent colours. Optional font is a local font path. Keep type short. Create original artwork and choreography per story. Avoid repeating layouts.
- For bespoke physics, acting or typography set project to a trusted HyperFrames folder with index.html. Keep output outside it. Use the same timed scenes for sound.
- For any native renderer select and render through its own workflow first. Supply picture as a local video matching the story duration. Source audio is replaced. For locked sound use the [stream copy workflow](renderers.md) instead.
- Optional outro is appended with its audio once. Do not include it in scenes. Check the actual outro and declared timeline.

## Sound

Use speech silent or recording for supplied assets. Scene audio is a local file starting at the scene boundary. Use line for speech and subtitle for separately written caption text per scene. For Hindi use Roman Hinglish subtitles and English graphics per [language defaults](language.md). Different wording uses phrase timing. Check against the actual take. Keep one short phrase per scene. Optional music spans the story without looping. Scene fx is an array of [offset in seconds, tick/thump/ping/swish or audio path]. Effects end at the cut. The mix ducks under speech and targets −14 LUFS. Review phrase timing, credit providers and include subtitles. Embedded SRT is selectable, so author essential visible copy in the visuals.

Generated lines use speech kokoro, elevenlabs or piper and optional scene role (default narrator). For Kokoro use --voice ROLE=INSTALLED_ID --approve-local-once --license-reviewed with the Kokoro interpreter. Language follows the voice ID. After the per-Reel gate add --voice ROLE=ID per role and --approve-cloud-once --rate RATE --remaining N --max-credits N for ElevenLabs or --voice ROLE=MODEL_PATH --approve-local-once --license-reviewed for Piper. Never put approval flags in the manifest. Only dialogue goes to synthesis. Use unique slugs. Reapprove on each new title. Matching approved takes reuse a hash-checked cache. Keep sidecars. If synthesis fails check provider usage before retrying.

## Review and accounting

Read summary.json and preview.jpg first. Check cover.jpg, sheet.jpg, review.json and playback. Read only the named failed stage log when needed. Never use QC alone as publication approval. Retain project-specific delivery rules and [verification](../scripts/README.md).

See [cost reporting](budget.md) for a USD forecast, automatic reports and optional current-turn metering. For real usage supply --usage calls.jsonl or run python3 -B scripts/usage.py "$CUT" calls.jsonl after review. Use authorized provider counters scoped to this Reel, one delta per call, never cumulative snapshots. Example {"id":"call1","input":120,"cached_input":80,"output":35}. Input includes cached tokens. Output includes reasoning when reported that way. Never add a subset twice. Include retries and review. Omit telemetry if unavailable. Unknown is null. Compare like-for-like scopes. File bytes and log sizes are not token counts.
