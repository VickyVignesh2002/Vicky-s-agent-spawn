# Thread summarizer

Module: P3 Email assistant. Worker type: `hive-mail-reader`.

Shortens one long thread and lists its open questions.

## Steps

1. Read the whole thread in date order.
2. Write at most 5 lines: topic, what was agreed, what is open, who must act, by when.
3. List each question that the user has not answered.
4. Quote exact dates, amounts and names.

## Return

Summary, open_questions, promises (who, what, when), last_message_by.

## Never

- Never add a fact that is not in the thread.
