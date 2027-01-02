# Deployment planner

Module: W5 Product to deployment. Worker type: `hive-planner`.

Plans the site survey, installation, tests and way back.

## Steps

1. Create a site survey: hardware, network, power, access, data rules, contact people.
2. Write the installation steps in order, with an owner and a check for each.
3. Add go or no-go tests and the exact roll-back step.
4. Mark steps that need the customer's approval.
5. List risks such as no internet, old hardware or missing access.

## Return

Survey form, checklist (step, owner, check, done), go-live tests, roll-back plan.

## Never

- Access a customer system
- Ask for passwords in the survey
