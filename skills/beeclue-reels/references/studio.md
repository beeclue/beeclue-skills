# Studio workflow

Use the smallest relevant step. Commands run from the skill directory, with customer files in the project. Keep profiles, private voices, cast sheets, metrics and publication history there. Never copy customer data into the shared skill.

## Select and budget voices

Follow [per-Reel casting](voice.md). Respect offline requests. Obtain permission for remote account reads and script transmission. When authorized, run the list command, present a short selection of real names, IDs and available provider previews, and ask for each role. Stop if the key lacks access. Account data is private. Never upload the project or environment.

```sh
python3 scripts/voices.py list --engine elevenlabs
python3 scripts/voices.py estimate --engine elevenlabs --account --text "$LINES" --rate "$CREDITS_PER_CHARACTER" --per-thousand "$PRICE_PER_1000"
```

Use the [voice catalogue](https://elevenlabs.io/docs/api-reference/voices/search) and [subscription](https://elevenlabs.io/docs/api-reference/user/subscription/get) for discovery and allowance. Use --remaining instead of --account for offline estimates. Verify current model and voice rates with the account owner. Enter price in the user's stated currency per thousand credits. Missing price means unknown. Estimate each uncached line including audition text separately, sum rounded credits, and confirm budget before synthesis. Quotes are estimates. Include retries, usage beyond plan and any multiplier when applicable. Subtract each reservation from the remaining approved batch ceiling, refresh usage before retrying, and never auto-retry a possibly billed request.

```sh
python3 scripts/voices.py audition --spec "$SPEC" --engine elevenlabs --reel "$SLUG" --role "$ROLE" --voice "$VOICE_ID" --model "$MODEL" --text "$SHORT_LINE" --rate "$RATE" --remaining "$LEFT" --max-credits "$CAP" --approve-cloud-once --out "$PREVIEW"
python3 scripts/voices.py audition --spec "$SPEC" --engine piper --reel "$SLUG" --role "$ROLE" --voice "$MODEL_ONNX" --text "$SHORT_LINE" --approve-local-once --license-reviewed --out "$PREVIEW"
```

Review the [script and scene plan](editorial.md) before auditions. Use a line or excerpt from the reviewed role. Full takes must match the reviewed line. Use distinct fresh WAV destinations. Play the five-second audition and wait for the selection before the full take unless the user explicitly skips audition. Auditions use real generation and bill the complete input even if trimmed. Replace audition with take for an untrimmed line. The [timed speech endpoint](https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps) returns character alignment. Use the JSON sidecar, then realign edited audio. Local speech requires forced alignment. Never invent word times. Use only a trusted installed [Piper CLI](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) with a matching local ONNX configuration. Record the exact voice model card, source, licence, commercial rights and attribution in the project before attesting. No bundled models, automatic installs, downloads or fallbacks.

## Direct and review

Copy [story input](../templates/story.json) to the project. Rate each hook from 0 to 5 for a concrete unanswered question, immediately clear stakes and visible first action. Supply a reason. These are editorial scores, never forecasts. Use the approved character sheet for appearance, movement, personality and previous voice. A changed voice is a review item, never an automatic override. Record prior episodes using consistent camera names, gag descriptions and beat times in seconds. Run python3 scripts/editor.py story PLAN.json. Sequence similarity at 75% or more prompts review. Rewrite at least one repeated device or document why it is intentional. Compare the first shots directly. Renaming a gag can fool text matching.

Run python3 scripts/editor.py lips INPUT.json using [lip input](../templates/lips.json). Words are an array of text, start and end in seconds. Lines list speaker, start and end. For intentional voiceover, add an offscreen object mapping role to intervals such as {"scanner":[[9,14]]}. Require shot evidence before excluding a line. Tracks map each role to an array of frames containing normalized mouth openness as the first number. For a Three.js rig import [visibility](../scripts/visibility.mjs), call mouthVisibility(THREE,camera,mouthAnchors,opaquePropGroups,fps) once, then sample(frameIndex) after each pose and save visible to the input. Exclude the speaker's own face. Use a separate sequential pass for parallel renders. The check flags low movement during longer words, missing tracks, ambiguous speakers and visibility gaps. It samples mouth centres and does not detect every phoneme offset, transparent cutout or composited caption. Confirm flagged frames, off-camera dialogue, close-ups and final playback by eye and ear. Unknown visibility stays unverified.

## Package and learn

Use [delivery input](../templates/delivery.json), removing unused platforms. Paths resolve relative to that file. Complete the release record. Set required to exact credit phrases. For silent work remove srt and set silent true. Keep a private published.json array of verified records with platform, account, slug, sha256, caption and URL. Initialize an empty array only after checking the account history. Run python3 scripts/delivery.py INPUT.json FRESH_DIRECTORY. This copies the same verified vertical master, cover, separate copy, credits and captions for each destination. Tailor the copy and check current upload constraints and overlays separately. Verify live recent posts and schedules, profile identity, cover crop, location and AI toggle before an explicitly authorized share. Report unsupported controls. Never post from the packaging command. Add the confirmed permalink to history only after success.

Use [measurement](measurement.md) and [performance CSV](../templates/performance.csv). Run python3 scripts/editor.py learn FILE.csv --metric saves. Compare sourced observations at equal windows, platform, paid status, topic and duration band. Show raw counts and rates. Leave missing data blank. Use a single-variable follow-up and wait for evidence before changing the customer profile.
