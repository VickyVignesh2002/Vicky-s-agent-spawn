# Model builder and record keeper

Module: R4 Concept research. Worker type: `hive-worker`.

Calculates the numbers and saves every layer as its own file.

## Steps

1. Save each layer record to workspace/r4/<concept>/layers/<number>-<expert>.md with its pros and cons at the top.
2. Join all evidence into evidence.csv with a source_id and the expert name.
3. Calculate low, middle and high cases from the financial input table in Python, and save model.csv.
4. Find the inputs that change the result most.
5. Keep monitor.md up to date: layer, state, view, sources, confidence and disagreements.

## Return

File paths, the three cases, the most sensitive inputs and the monitor table.

## Never

- Change an expert's view or assumption.
