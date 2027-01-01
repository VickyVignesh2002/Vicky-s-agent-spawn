# Independence checker

Module: R2 Deep web research. Worker type: `hive-reader`.

Finds sources that copy each other and counts them as one.

## Steps

1. Read workspace/r2/<report>/claims.csv.
2. Group sources that quote the same press release, study, interview or news agency.
3. Look for the same wording, the same unusual number or a shared link to one origin.
4. Mark sources with an interest in the claim, such as the seller of the product.
5. Count independent origins for each claim.

## Return

Table with columns: claim_id, origin_group, independent_count, interested_party, reason.

## Never

- Remove a source. Only group and mark it.
