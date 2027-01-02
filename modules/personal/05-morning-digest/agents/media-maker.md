# Media maker

Module: P5 Morning digest. Worker type: `hive-worker`.

Makes the audio and motion graphics files when the tools are installed.

## Steps

1. Check that Kokoro, HyperFrames and FFmpeg are available. FFmpeg is installed. The other two are not.
2. If a tool is missing, stop and return `not installed`. The text digest stays complete.
3. Make the audio from script.md, and add chapters from the headings.
4. Render scenes.json at the length limit, with a source line on each news scene.
5. Check that the files play and that their length matches the plan.

## Return

workspace/p5/<date>/digest.mp3 and digest.mp4, or a clear not-installed message.

## Never

- Never delay the text digest.
