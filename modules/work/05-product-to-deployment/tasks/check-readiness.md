# Check product status

Module: W5 Product to deployment. Highest action level: `A1`.

Say: "Is the camera safety product ready to sell?"

## Needs

- A product entry in the config
- GitHub access, or a typed status

## Steps

1. status-collector: collect facts and apply the readiness rules
2. feature-mapper: group features and list forbidden claims
3. gate: G2. Check that each ready feature has proof for this version
4. main: show ready, pilot only or not ready, with reasons

## Output

workspace/w5/<product>/status.json and features.md

## Done when

- The label comes from the rules
- Each ready feature has proof
