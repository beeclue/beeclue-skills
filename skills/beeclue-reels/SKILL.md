---
name: beeclue-reels
description: "Create or review Instagram Reels, YouTube Shorts and TikTok videos. Use for customer brand discovery, multi-narrator stories, Remotion, HyperFrames, hook variants, concept boards, character comedy, timed scripts, local rendering, captions, release QC, content calendars and performance reviews. Excludes account administration and automatic posting."
---

# Short-form production · 1.5.1

Identify the active customer root. Read its instructions and blueprint/profile.md when available. Keep the customer's layout, language, delivery specs, installed tools and approved aesthetics. Never infer a brand from the skill name or import another project's assets, metrics or preferences. Store all work in the customer's project, never here. No secrets in records. Confirm unresolved consequential choices only. Separate experiments from standing preferences.

**Before every new Reel with generated speech**, follow [voice selection](references/voice.md) and run scripts/voice_gate.py. Flag missing keys by name. Ask for an ElevenLabs voice per Reel and per role, even with a saved cast. Wait for the answer. Local speech requires a manual override for this Reel only. No automatic fallback. These rules supersede inherited voice defaults.

**Creative diversity.** For each new topic, apply the [fresh concept check](references/creative-direction.md) before choosing a hook or renderer. Keep approved brand styling. Never carry over a mascot, cast, setting or visual metaphor just because it appeared in a previous Reel. Reuse a story world only on explicit request. Respect the scope of revisions and controlled comparisons.

For new videos use the [motion workflow](references/motion.md) for narrator-led direction, shot planning, renderer choice, A/B previews, silent viewing, audio handoffs, readability and mastering. Use the current customer profile to determine character and narration rules. For every Reel follow [hook and renderer selection](references/renderers.md). Start with the muted opening and viewer action. Run templates/motion/choose.mjs with the visual format and any explicit engine before setup. Preserve a locked soundtrack on visual comparisons. Record measured outcomes after release when available.

Use the [studio workflow](references/studio.md) for voice discovery, cost estimates, auditions and local Piper. Before animation, score three hooks and compare past camera, beat, joke and cast choices. During review check lip cues and occlusion. Before delivery run platform and duplicate checks. Learn from sourced observations only.

## Route by the requested outcome

Start with the most complete input. Preserve recordings, approved scripts and previous versions. Load only relevant links. Stop at the requested stage.

- **Onboard** with [discovery](references/discovery.md) and a [profile](templates/profile.template.md). A missing profile need not block a generic pitch. Keep unknowns visible.
- **Pitch** with [creative direction](references/creative-direction.md). For a new look give three distinct boards for one story, then wait for selection. For a new story in an established style vary the mechanism instead.
- **Plan** one problem, observable change and viewer action in a [brief](templates/creative-brief.template.md). Compare three [hooks](references/hooks.md) unless locked. Use [story structure](references/storytelling.md), a [script](templates/script.template.md) and [shot table](templates/storyboard.template.md). Label fiction, demonstrate claims and remove unsupported implications.
- **Direct** with [characters](references/characters.md), [acting](references/animation.md), [physical comedy](references/physical-comedy.md), [camera](references/cinematography.md) and [sound](references/sound-design.md) where relevant. Test an opening, transition and payoff before full production.
- **Produce** using [production](references/production.md), [rights](references/asset-licensing.md), [captions](references/captions.md), [specs](references/specs.md) and [local commands](scripts/README.md). Check installed tools first. Respect budget and local-only preferences. Get authorization before sending private material to services. Save a fresh version.
- **Review** with [quality control](references/quality-control.md). Compare existing cuts at matched story beats and timestamps. Report observed defects with fixes. Review alone leaves inputs and profile unchanged.
- **Package** requested [copy](references/copy-templates.md), local links, credits and a [release record](templates/release-record.template.md). Separate automated results, human checks, open risks and creative approval. Never imply an unperformed check passed. Stop at delivery. Publishing is a separate explicitly authorized task. Never push automatically.
- **Batch** with [planning](references/planning.md). **Learn** from [measurement](references/measurement.md) only when requested. Never manufacture results.
