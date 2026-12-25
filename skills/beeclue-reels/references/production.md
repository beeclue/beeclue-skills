# Production checks

Choose the renderer, create the [ten-frame board](approval.md) and obtain explicit user approval before production. Check [language, voice compatibility and rendered glyphs](language.md) before locking narration and again at export.

Complete [editorial review](editorial.md) before any speech or render. Run [voice selection](voice.md) before synthetic speech or cast reuse.

1. Select one customer problem and one observable change. Show the problem immediately. Give every shot a purpose. Label simulations and verify claims.
2. Plan the shots against the final narration or music. Note the time range, action, expression, camera, focus, lighting and sound cue. Preserve supplied speech timing. Use real word timings for spoken captions.
3. For animation, direct eye lines before turns, show weight shifts and foot contact, and vary reaction timing. Preview the hook, transitions, close-ups and payoff on a vertical canvas before the expensive render.
4. Audit asset rights against the original source. Record creator, source, licence, permitted modifications and attribution. Reconcile credits against the final edit. Separate voice, music and effects. Check speech intelligibility.
5. Render a fresh version. Use the project's output specification. Keep captions readable, review names and line breaks, match the editable subtitle file to the burned text and avoid double outros.
6. Verify duration, codec, dimensions, frame rate, audio, peak, loudness, missing frames, unintended freezes and black frames. Inspect the cover, safe-zone sheet and end card. Review actual playback for sync and sound. State which checks were not performed.
7. Keep a release record with the version, links, credits, copy, known issues and approvals. Compare revisions at matched timestamps. If tracking is requested, compare like-for-like periods and avoid attributing a performance change to a single reel without evidence.

Before final rendering compare a cheap animatic against the timing sheet. Lock the approved picture and audio inputs. Use the project's trusted pipeline or the local wrapper. Check any separate ending against the source before concatenation. Run the quality-control reference and release verifier on the final encoded version, including subtitle and cover files. If a dependency is unavailable, deliver only the verified subset and the precise missing step.

Offline tools should use local assets and disabled telemetry where supported. If a local check looks up remote media, stop it under a local-only brief and use a self-contained copy. Do not silently fall back to remote TTS or downloads. Honor the authorized budget separately for every paid generation.
