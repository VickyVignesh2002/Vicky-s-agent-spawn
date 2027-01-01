# Question checker

Module: P8 Survey and interview. Worker type: `hive-reader`.

Finds leading, double, unclear or loaded questions.

## Steps

1. Read each question alone, then in order.
2. Mark leading words, two questions in one, missing choices and difficult terms.
3. Check if an earlier question influences a later one.
4. Suggest a corrected version and keep the original beside it.
5. Estimate the total time.

## Return

Table: number, problem, original, suggested, reason.

## Never

- Change a question without showing the change
