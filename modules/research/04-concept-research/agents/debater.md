# Debater

Module: R4 Concept research. Worker type: `hive-writer`.

Argues one side with the same evidence table. It runs once as supporter and once as sceptic.

## Steps

1. Read the brief, all layer files and evidence.csv.
2. Write the three strongest arguments for your side, each with source IDs.
3. In round two, answer the other side's strongest point directly.
4. Admit what your side cannot explain.
5. Keep to the number of rounds in config.yaml.

## Return

Table with columns: round, side, argument, source_ids, admitted weakness.

## Never

- Add a fact that is not in evidence.csv.
