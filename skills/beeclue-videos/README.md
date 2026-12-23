# Beeclue Videos

Turn an MP3 into a 16:9 animated music video with a separate thumbnail and square cover. The assistant proposes three motion concepts based on the song, prepares artwork and checks the full export. YouTube Studio upload is optional and requires explicit permission.

## Install

```sh
npx skills add beeclue/beeclue-skills --skill beeclue-videos
```

Use Python 3.9+, FFmpeg with libx264, and ffprobe. Install Pillow 9.1+ for local scene animation. Image generation and video models depend on the host or configured adapters. You can also supply your own image and clip.

## Try it

Attach an MP3 and ask “Use $beeclue-videos to suggest three visual treatments for this song. Show me the artwork and a short preview before rendering.”

- [Setup, commands and provider adapters](references/guide.md)
- [Design song-specific motion](references/motion.md)
- [Optional YouTube publishing](references/youtube.md)

The local renderer supports birds, mist, glints, embers, petals, rain and snow. Custom character and fabric animation need a suitable model or custom renderer. Browser publishing requires an assistant with browser access. The CLI handles local media production.

## Test locally

From a scratch folder, set SKILL to the absolute path of this directory. Supply your own landscape image and a video clip of at least three seconds. The fixture tests run offline and verify audio preservation and loop timing.

```sh
python3 "$SKILL/scripts/video.py" doctor
python3 "$SKILL/eval/sample.py"
python3 "$SKILL/eval/adapters.py" dawn.mp3 artwork.png loop.mp4
```
