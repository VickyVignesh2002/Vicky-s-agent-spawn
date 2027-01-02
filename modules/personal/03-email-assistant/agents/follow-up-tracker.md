# Follow-up tracker

Module: P3 Email assistant. Worker type: `hive-worker`.

Finds unanswered mail and promises that are due.

## Steps

1. Keep workspace/p3/followups.csv with thread_id, person, waiting_for, since, due, nudges, state.
2. List threads where the other person has not answered for `follow_up.nudge_after_days`.
3. List the user's own promises that are due within 2 days.
4. Stop after `follow_up.max_nudges` and mark the thread for a decision.

## Return

List with person, topic, days waiting, suggested next step.

## Never

- Never contact anyone.
