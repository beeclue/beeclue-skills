# Installation and use

Copy the whole beeclue-videos directory into the host's skill directory (for example ~/.agents/skills) and start a new session. For manual use point the assistant to SKILL.md. Use Python 3.9+ and FFmpeg with ffprobe, libx264, zoompan, eq, blackdetect, silencedetect and freezedetect on PATH. On macOS use brew install ffmpeg. The sample also needs libmp3lame. Local scene animation requires Pillow 9.1+ (python3 -m pip install Pillow in a virtual environment). Supplied video clips need only the standard library and FFmpeg.

Example request — “Use $beeclue-videos with evening.mp3. Make a watercolor river at dusk, with slow ripples and no text.” For a revision say “Keep the artwork and make the motion gentler.”

From the project directory, set V to the installed script. Quote paths containing spaces.

```sh
V="$HOME/.agents/skills/beeclue-videos/scripts/video.py"
python3 "$V" doctor
python3 "$V" inspect evening.mp3
python3 "$V" render evening.mp3 --art river.png --style watercolor --mood serene --prompt "Quiet river at dusk" --source "host image tool" --local --scene river.json
python3 "$V" render evening.mp3 --art river.png --clip ripples.mp4 --style watercolor --seamless
```

Use --language for verified language. Inspect reads embedded tags and properties. For untagged music the host supplies musical interpretation. If local Whisper and its model are installed, run whisper evening.mp3 --model small --output_format json --output_dir analysis and review language and transcript. Singing can produce false transcriptions. Keep uncertain fields unknown.

## Provider contract

Native integrations run in the assistant. Discover callable tools in the active session, including connected models. For Codex use image_gen when available and retain its saved file. On Claude check connected image tools. On Gemini check exposed image output. Save returned files locally and pass --art and independently --clip. A host with only text support needs an adapter or artwork from the user. The CLI cannot invoke chat tools directly.

Copy config.json outside the skill and pass --config /absolute/settings.json. Defaults are 1920×1080, 30 fps, 12 seconds and H.264 CRF 17. Use 1280×720 for previews. Lower CRF increases quality and size. Set seconds to cover the complete input loop. Longer clips are trimmed. Reverse mode buffers frames in memory, so use short clips. Avoid reversing directional events like falling rain. For those supply an already looping clip and --seamless. Create river.json to fit the artwork using [motion direction](motion.md). Local mode locks the camera and composites independent animated layers.

For an independent provider set image_command or animation_command to a trusted argument array such as ["python3","/absolute/my_adapter.py"]. Each executable reads one UTF-8 JSON object from stdin with style, prompt, width, height, fps, seconds and absolute output path. Animation also receives image, the absolute PNG path. Write the requested PNG or MP4, wait for completion and exit zero within 30 minutes. Never store keys in configuration or prompts. Use environment credentials inside the adapter. No audio is passed to adapters. Run render with --style and --prompt without --art to invoke the image command. Supplied files override commands. --local bypasses the animation command. To add another backend implement this same contract, test it against a disposable project and inspect its output. No changes to muxing are needed.

## Delivery and recovery

Each run uses output/song-name with numeric suffixes on collisions. Override the parent with --output. Files include audio/original.mp3, artwork/generated-artwork.png, animation/animation-clip.mp4, thumbnail/thumbnail.jpg, final/song-name-final.mp4 and metadata/project.json. The separate 1280×720 JPEG uses a center crop with subtle contrast and color enhancement. Check the focal point. Regenerate off-center compositions if needed.

The soundtrack is stream-copied without normalization. MP3 in MP4 may have limited player support. If the user authorizes conversion, make a separate AAC compatibility copy. Timing can differ by a video frame and MP3 encoder padding. Validation checks packet payload hashes, full decode, cadence, black frames, stream timing and thumbnail. Review freeze and silence flags in context. Failed exports may leave partial files for diagnosis. Fix the reported stage and rerun in a fresh version. If a provider fails, inspect its executable, output and authorization before retrying. For missing filters install a full FFmpeg build. For offline smoke testing run eval/sample.py from a fresh directory and render dawn.mp3 with the Dawn Bells painting and --scene eval/dawn.json --local. Test both command interfaces with python3 eval/adapters.py dawn.mp3 artwork.png loop.mp4 using a clip at least three seconds long.
