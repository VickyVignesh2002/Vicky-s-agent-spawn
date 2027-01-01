# Cross-checker

Module: R2 Deep web research. Worker type: `hive-researcher`.

Looks for a second independent source, and for evidence against each key claim.

## Steps

1. Take the claims that decide the answer and have fewer than two independent origins.
2. Search for a different origin, using other words than the first search.
3. Search for the opposite claim, a correction or newer data.
4. Check dates, so old data is not used as current.
5. Label the claim cross_checked, supported, disputed or unverified.

## Return

Table with columns: claim_id, label, second_source, second_quote, opposing_source, opposing_quote, note.

## Never

- Call two copies of one story cross-checked.
- Hide a source that disagrees.
