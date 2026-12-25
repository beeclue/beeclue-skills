# One Reel per conversation

Use a fresh thread per new title when available. A skill cannot reset a chat. If the host needs explicit thread creation permission, keep working in place and prepare the next handoff. Never fork a duplicate production automatically. Keep revisions with the same project. From the skill directory:

    python3 -B scripts/budget.py handoff "$ROOT" --recent "$OLD/next.json" "$LAST/next.json"

Use the returned prompt with the new topic. Only the last three hook, novelty and renderer summaries travel. Keep them local. Read the current project rules, profile and brief. Open detailed references only for decisions they change. Never import past approvals. Pick fresh concepts before reusing components. Consolidate file checks, generate only new creative work, keep logs local, inspect the compact sheet then targeted frames. Always keep QC, legibility, sound, rights and release review.

## Flexible USD planning

Use the treatment the audience needs. Planning bands are advisory API-equivalent estimates. They never grant spending authority, block a good story by themselves, or set a minimum spend. Explicit customer and provider limits still apply.

| Manifest tier or --tier | Production | Planning USD |
|---|---|---|
| simple | Simple educational demonstration | 0.50–1.00 |
| animated | Creative animation, default | 1.00–2.00 |
| premium | Premium storytelling | 2.00–3.00 |
| showcase | Client portfolio | Agree per brief |

Status compares the estimate with the upper end. A showcase without a target reports unbudgeted. A target in a supplied pricing file overrides the band. Choose a tier before review, never to excuse an overrun. For a check use --tier simple, animated, premium or showcase. Final reports reuse the build tier.


Default model rates are a [published GPT-6.3 Astra snapshot](https://openai.com/index/introducing-gpt-6-3-astra/). For another price, model or plan, pass --rates with a local JSON file named pricing.json, for example:

    {"model":"gpt-6.3-astra","input":8,"cached_input":0.40,"output":40,"target":2.00}

Token rates are USD per million. Optionally set voice_usd_per_credit from a verified plan. Zero only when no incremental charge applies. Credits are estimates per unique new take, not a provider invoice. Cache hits are shown separately. Previously incurred narration costs, hosting, hardware and subscriptions are outside the build estimate. Unknown costs stay null.

    python3 -B scripts/budget.py check --forecast 10000 150000 8000
    python3 -B scripts/budget.py check --meter --forecast 1000 20000 1500

Forecast arguments are additional uncached input, cached input and output across all calls. Check is model-only. First example forecasts USD 0.46 for the model. This is a planning scenario. Use fresh input = total input minus cached input. Count reasoning once within output. Preserve time for script refinement and visual review. When tight, reduce repeated context and calls, never sacrifice distinctive ideas, accessibility or required checks. Do not silently change a chosen model.

## Measuring a build

Use compact.py with --brief for a single short result. Every completed build saves cost.json and next.json. Include --meter for authorized local Codex accounting in a single uninterrupted production turn. It reads the current thread's event counters through the most recent available event only. No prompts are saved. Unknown model, missing baseline or incompatible counters mean unknown cost. A new user message resets this scope. Never equate a partial turn or a fixture replay with a full production.

For multi-turn production use --usage calls.jsonl with complete, authorized, deduplicated per-call deltas including retries and review. See [input format](compact.md). Supply one model per file and matching rates. After review run once with the entire scope, not only the increment:

    python3 -B scripts/budget.py final "$CUT" --usage calls.jsonl
    python3 -B scripts/budget.py final "$CUT" --meter

Choose one. The second works only in the original turn. Use original pricing and an unchanged export. cost-final.json supersedes the build snapshot. Do not sum the two reports. Record later paid voice takes separately when comparing multiple builds. Report scope, excluded calls, new and cached input, output, voice credits, estimated dollars and target status. These are API-equivalent estimates, not billed charges.
