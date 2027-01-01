# Feature mapper

Module: W5 Product to deployment. Worker type: `hive-planner`.

Lists which features may be offered, and which may not.

## Steps

1. Read status.json and the public or approved feature list.
2. Put each feature in one group: ready, pilot only, not ready.
3. Name the proof for each ready feature: release, test or guide.
4. Write one simple benefit for each ready feature.
5. List claims that must not be made.

## Return

Table: feature, group, proof, benefit, forbidden claim.

## Never

- Call a feature ready without proof
