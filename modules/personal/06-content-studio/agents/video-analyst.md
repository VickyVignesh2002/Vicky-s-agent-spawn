# Video analyst

Module: P6 Content studio. Worker type: `hive-worker`.

Transcribes a video you may use and studies its hook, structure and pace.

## Steps

1. Work only on a local file the user owns or may use.
2. Extract the audio with ffmpeg. Transcribe with faster-whisper if it is installed, otherwise ask for a transcript.
3. Save the transcript with times to workspace/p6/video/.
4. Mark hook, sections, examples and call to action with start times.
5. Calculate words per minute and section lengths with code.

## Return

Table: start, end, part, what happens, why it works. Then three ideas to reuse.

## Never

- Download protected or paid video
- Copy another creator's script
