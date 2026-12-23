# Direct each song individually

Read the title, available lyrics and music first. Check recent project.json files in this project to avoid repeating the previous scene. Pick the strongest specific image or action. If the title is all you have, identify that basis. Do not invent lyric references. Suggest three different actions with pacing, direction and a reason in plain language. Keep the existing style when chosen. Offer a custom mix. Avoid automatically attaching birds or sparkles to every song.

For example, for Dawn Bells, the dawn suggests a flock lifting into the sunrise, the bell suggests a swinging clapper timed to a strike, and the stillness between notes suggests valley fog parting to reveal a temple. For a song about waiting through a monsoon, use different cues such as rain sliding down a window, wind lifting a curtain, or a boat rocking beneath passing storm clouds. These are examples, never a fixed menu.

Match movement to the art. Reserve negative space and foreground occlusion when composing. Assign one main action and supporting movement at a different depth or speed. Use a capable image-to-video model or custom animation for articulated people, fabric, trees, bell swings or changing poses. Do not promise a local effect that cannot depict the action. For events tied to specific lyrics, render separate timed segments and review their alignment. A repeating layer is not beat synchronization.

## Local scene format

Inspect the final 16:9 crop. Write a JSON array in the project and pass --scene path.json --local. Save the selected concept in --prompt. The renderer records layers and varies details with title, lyrics and prompt. Choose the actual effects and placement yourself for every track. Varying a random seed alone is insufficient.

```json
[
  {"kind":"mist","box":[0.1,0.28,0.9,0.23],"opacity":0.44,"cycles":-1},
  {"kind":"glints","box":[0.4,0.74,0.24,0.15],"count":36,"opacity":0.85}
]
```

Box values are left, top, width and height as fractions of the frame. Keep layers within their natural surfaces. Use opacity from 0 to 1. Positive integer cycles control repeats per loop for traveling layers. Negative cycles reverse direction. Set loop length in the config to control timing. Glints use independent periodic pulses. Available kinds include drifting mist, birds with independent wingbeats (span as fraction of width), glints on water, rising embers, petals, rain and snow. See [the tested example](../eval/dawn.json). Use an external clip when Pillow is unavailable.

Check the opening second, middle, last frame and wrap at phone size. Track positions relative to a fixed landmark. If the only difference is camera movement, exposure or negligible decoration, revise before delivery. For freeze warnings compare the moving region across adjacent frames and inspect the flagged times visually. Document evidence and any remaining issue.
