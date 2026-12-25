# Local evaluation

Run python3 -B eval/editorial_test.py for local preflight, blocked calls and planning bands. Use independent beginner feedback to evaluate comprehension when available. Never treat a rubric score as evidence of viewer response.

Run python3 eval/smoke.py from the skill directory. Requires FFmpeg, ffprobe and Python 3.9+. Synthetic patterns test the pipeline, not creative quality. A real renderer test needs a trusted local composition and the commands in scripts/README.md.

Run each scenarios/ brief separately in a clean temporary customer project. Give the agent only the request, then compare its work against the remaining criteria. Mark each criterion passed, failed or unobserved with evidence. Check that private details and pilot preferences never transfer between test clients. A dry run grants no publishing authorization.

Run python3 -B eval/compact.py for temporary offline builds, usage arithmetic, voice and cache checks and simulated Instagram requests. No live credentials are needed. For an optional picture test, copy templates/reel.json and approved local GSAP to a temporary project, add original scene art and follow the [compact guide](../references/compact.md). Inspect the exported video and sheet. Compare bytes in summary.json with stage logs from the same run. Only use measured token deltas for model usage claims.

Run python3 -B eval/budget_test.py for offline accounting and handoff regressions. Compare repeated local renders by checking video and audio hashes separately. Confirm closing cue placement and keep fixture usage separate from new production cost.
