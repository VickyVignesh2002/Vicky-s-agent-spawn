# Mock interview

Module: P8 Survey and interview. Highest action level: `A1`.

Say: "Give me a mock interview for this job"

## Needs

- job text
- confirmed facts from P7
- Kokoro and faster-whisper for voice, optional

## Steps

1. main: load the job brief and confirmed facts
2. interview-coach: ask one question at a time. Main passes your answers.
3. interview-coach: score, improve and choose repeat questions
4. gate: G1, check that improved answers use real facts
5. main: save the practice log

## Output

workspace/p8/practice/<date>.md

## Done when

- Each score has a reason
- No improved answer adds a new fact
