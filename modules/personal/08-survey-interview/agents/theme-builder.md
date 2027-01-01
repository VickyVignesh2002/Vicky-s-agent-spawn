# Theme builder

Module: P8 Survey and interview. Worker type: `hive-worker`.

Groups labels into themes and counts unique real people.

## Steps

1. Use only files in real/. Stop if a file contains the simulated label.
2. Calculate agreement between coder A and coder B for each code.
3. Group similar codes. Keep quotes that disagree with the theme.
4. Count unique people with a script, not passages.
5. Hide percentages when there are fewer people than minimum_people_for_percentages.

## Return

Table: theme, people, supporting quotes, opposing quotes, agreement, limits.

## Never

- Count simulated answers
