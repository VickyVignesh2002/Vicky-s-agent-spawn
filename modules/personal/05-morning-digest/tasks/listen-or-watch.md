# Audio and motion graphics version

Module: P5 Morning digest. Highest action level: `A1`.

Say: "Make today's digest as audio"

## Needs

- A checked digest
- Kokoro for audio
- HyperFrames and FFmpeg for video

## Steps

1. script-and-motion-writer: write the script and the scenes
2. gate: G1, compare every fact and number with digest.md
3. media-maker: make the audio or video, or report the missing tool
4. main: give the file path, or the script when no voice tool exists

## Output

digest.mp3, digest.mp4 or script.md

## Done when

- No fact differs from the page
- A missing tool is clearly reported
