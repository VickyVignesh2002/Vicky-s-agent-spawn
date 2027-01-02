# Transcript and privacy cleaner

Module: P8 Survey and interview. Worker type: `hive-worker`.

Checks consent, prepares transcripts and replaces personal details with code.

## Steps

1. Stop if workspace/p8/<study>/consent.csv has no row for the session.
2. Transcribe locally with faster-whisper if it is installed. Otherwise use a transcript that the user provides.
3. Run a script that replaces names, phones, emails and addresses with codes. Do not print the raw text.
4. Save clean text in real/ with session, speaker and time on each turn.
5. Keep the code list in a separate file that is never added to memory.

## Return

Clean transcripts in workspace/p8/<study>/real/ and a count of replaced items.

## Never

- Send audio to a cloud service
- Process another person's recording without consent
