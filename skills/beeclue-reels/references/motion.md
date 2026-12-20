# Narrator-led production and renderer selection

Read the approved profile first. Ask about editorial voice, narration language, number of voices, preferences for silent action versus dialogue, visual style and available tools. Preserve character-led projects when requested. Choose the customer’s renderer when specified. Use Remotion for narrated editorial work, React, kinetic type, documentary edits, website demonstrations and integrated Three.js. Existing HTML and GSAP stages use HyperFrames. Never convert a finished project just to change renderers.

## Story and edit

1. Start with a visible contradiction. Offer three hooks and run the existing story comparison. Write a narration outline before building visuals. Give each narrator a job such as question, evidence or explanation. Reserve a new voice for a real shift in perspective. Follow [voice selection](voice.md) and [studio workflow](studio.md) for every generated role and budget. The example contains timing placeholders only.
2. Write a shot table with start, end, speaker, visual evidence, camera, focal point, reveal, transition and sound. Pair each abstract point with a physical metaphor and a literal demonstration. For example, the metaphor of an endless queue can cut directly to an observed checkout delay. Use real footage with rights and redactions or clearly identify a fictional interface. No invented analytics. Alternate wide context, inserts, tracking and quiet holds when warranted.
3. Pick one meaningful focus per shot. Establish a type scale and palette. Shape anticipation, action, settle and reaction through frame-based interpolation. Use restrained sound bridges, impact cues and ambience specific to the scene. Align shot changes to actual timed narration. Stage silent characters through gesture and eye lines. Never apply mouth checks to intentional voiceover.
4. Review two looks at the same timing before final export. Watch once muted to check the cause and effect, then listen without picture for distinct roles, handoffs and space around the payoff. Check on phone with overlays. Review performance and repetition as in v1.3. Neither a high hook score nor a clean technical pass authorizes posting.

## Local runtime

Prefer an existing trusted project. For a new project copy the [motion starter](../templates/motion/package.json) directory including src to a new workspace, create public and out directories and install pinned dependencies only with authorization. Check Remotion eligibility at https://www.remotion.dev/license before production. Keep the local dependency lock. Official Remotion agent skills are optional and installed separately. Never deliver dependencies, generated media or customer secrets with the reusable skill.

From the starter directory run the following on macOS or Linux. Use the customer's Python and require Node, FFmpeg and ffprobe. The proof script creates three generated tones only. Never treat them as voice assets.

```sh
python3 proof.py
npm test
npm run studio
```

Use another terminal to run the checked workflow. Use fresh output names. The Studio listener is restricted to IPv4 loopback. A new runtime can require a browser download. For offline production verify an installed browser and all assets before starting.

```sh
npm run check
npm run auto -- src/brief.json out/first.mp4 Editorial-A
npm run auto -- src/brief.json out/second.mp4 Editorial-B
python3 finish.py out/first.mp4 out/master.mp4
```

Use [brief](../templates/motion/src/brief.json) as a schema example. Studio uses src/brief.json. Edit it in a dedicated project copy to preview another story. Set mode to production, minimumNarrators from the profile, roles to selected speaker labels, and each line's src to a distinct aligned local clip relative to public. Set its start and end in seconds from recorded speech. Each line is one short caption and must fit its shot. For longer lines split the audio on real phrase boundaries and supply the aligned clips. Preserve the source. The checker requires an audio file for every production line. Complete the voice gate separately. Put only trusted local assets in public. For a bed add a sound with kind music, start, volume and src. It ducks beneath narration. Use sounds for effects. Use type, web, lens, image or video scenes, with media for local stills and muted video. Replace the sample labels, tags and six web items with the project's copy. The fourth item is the web focus. Customize [components](../templates/motion/src/index.jsx) for different devices and layouts. Provide altPalette and altScenes for a second treatment. These templates are examples, never standing customer preferences.

The [checker](../templates/motion/check.mjs) routes by format or explicit engine. For HyperFrames supply a JSON file with format html or gsap, fps and project pointing to a trusted directory containing index.html. Set HF_BIN to the installed executable. Run npm run auto -- BRIEF.json NEW.mp4. No output argument runs checks only. Review timing, caption length, palette contrast and declared scene alignment warnings. These checks cannot identify incorrect narration, detect every visual overlap or replace the mute review. Direct CLI or Studio exports bypass preflight.

The [finisher](../templates/motion/finish.py) expects audio and performs two-pass FFmpeg loudness mastering. Add --ending PATH only when a separate approved contact card is required and absent from the story. Then run qc.py, safe-zone overlays, caption checks, manual review and delivery.py. Include technical warnings and skipped reviews in the release record. Keep proof outputs out of publishing packages.
