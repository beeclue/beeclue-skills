# Choose the opening, then the renderer

Repeat for every Reel, even in a series. A customer's explicit choice takes priority. A prior renderer is history. No renderer guarantees distribution.

1. Specify audience, a single viewer action, the visual they understand muted in the first second and a visible payoff. Score three hooks using [hooks](hooks.md). If an opening is locked, respect it. Consider a visible result, surprising transformation or A/B choice. Reject unsupported claims.
2. Select a format for that opening. Use the local selector below. Default engine to auto. Set opening, format, payoffFormat and sceneFormats using catalog tags for the actual shots. The selector ranks eligible opening candidates by coverage. Apply editorial judgment to the shortlist and save your decision and constraints. Never copy an example engine as a user override. Compare viable treatments on first-frame legibility, speed to proof, novelty relative to the last three posts, production time and rights. Prefer the simplest local workflow that delivers the winning treatment. Use realism when the story benefits. Record why the runner-up lost. A time limit or missing dependency never silently overrides a named choice.
3. Save the selection before preparing the [ten-frame sheet](approval.md). Recheck it before full production. Preview the first two seconds on mute at phone scale. Check reading time, contrast and safe zones. Verify the requested action is visible. Reuse an approved existing master by stream copy on a same-audio edit, compare demuxed audio hashes, retain timestamps and check rights. Keep versions separate.
4. Run the project's native checks before export, then delivery and platform checks on the final MP4. See [measurement](measurement.md). Log views at 48 hours and seven days on each platform, early retention if available, shares per reach and actual enquiries. Hold other variables fixed when testing a hook. A full visual redesign tests a treatment, not just a hook. Never infer trend or a winner from production quality.

## Local selector

From the skill directory run node templates/motion/choose.mjs --list for formats and detected tools. Run node templates/motion/choose.mjs /absolute/path/to/selection.json from an environment with the project binaries on PATH or run the selector by absolute path from the project. HF_BIN can point to the local executable. Example input follows.

    {"format":"transformation","engine":"auto","hook":"A button turns into a door","goal":"shares"}

Use opening to specify a first-shot format different from the body. An ordered openingFormats array can list viable alternatives for that hook. These are human creative decisions. The selector does not predict views from text. Specify engine to override the shortlist. Missing engines return status 2. Detection checks files only. Verify browser capabilities, GPU, codecs and commercial rights separately. Only add an engine to the verified array after its conditions below are met. No downloads, account changes or billable calls. The selector provides recommendations. The motion starter renders only validated HyperFrames and Remotion projects. Native tools require their own assets and execution. Never feed a native project to the React fallback.

## Free local workflows

| Route | When the hook depends on | Execution |
|---|---|---|
| hyperframes | Website UI, kinetic type, split tests, layer reveals | Trusted HTML, deterministic paused timeline, check and render with pinned CLI |
| ffmpeg | Real screen capture, fast edits, direct comparison | Trim or stack aligned footage, use a local filter graph and check the export |
| canvas-svg, lottie-web | Vector transformations, diagrams or interaction icons | Seek frames inside HTML via a single timeline, then HyperFrames capture. Use licensed source art |
| three-webgl, three-webgpu, three-pathtracer | 3D product motion, GPU scenes or lighting-led macro shots | Render a deterministic browser scene to a frame sequence. Verify actual WebGPU adapter or tracer dependencies and convergence before marking verified |
| blender-eevee, blender-cycles | Rigid bodies, miniature sets, light or material payoff | Use Blender's installed engine identifiers. Test one frame, estimate cost, render a resumable PNG sequence and encode with FFmpeg |
| godot | Playable-looking interactions | Use movie writer mode with a fixed seed and time step |
| manim | Diagrams, maths or explainers | Render a trusted scene with Manim Community, composite the resulting clip |
| opentoonz, synfig, krita | Hand-drawn animation or vector characters | Author timed drawings and export a numbered PNG sequence |
| kdenlive, shotcut, olive | Interviews, footage and manual editorial cuts | Native timeline and local render queue, check frame rate and audio sync |
| natron, povray | Compositing or ray-traced inserts | Render an image sequence with the native tool, review and encode locally |

These are an extensible set of options, not a claim to cover every renderer. Check the licence of each library, asset, font, codec and add-on. Keep the brand blueprint in the customer project.

## Conditional routes

[Remotion](https://www.remotion.dev/license), [Unreal](https://www.unrealengine.com/en-US/license), [Rive](https://rive.app/pricing) and [Resolve](https://www.blackmagicdesign.com/products/davinciresolve) need eligibility, feature and export checks. Only select a no-charge route for this project. Rive playback and editor exports differ. Paid-only features, trial watermarks and noncommercial editions are not free commercial workflows. No paid fallback. For native tools provide a lawful local export or a setup decision.

Reference links include [HyperFrames](https://github.com/heygen-com/hyperframes), [Blender](https://www.blender.org/about/license/), [Three.js](https://github.com/mrdoob/three.js), [GPU path tracer](https://github.com/gkjohnson/three-gpu-pathtracer), [FFmpeg](https://ffmpeg.org/legal.html), [Godot](https://godotengine.org/license/) and [Manim](https://www.manim.community/).
