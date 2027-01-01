# Framer and expert gate

Module: R4 Concept research. Worker type: `hive-planner`.

Turns a rough idea into a clear question and picks the experts that help.

## Steps

1. Restate the concept, goal, user, country and limits in five lines. Ask at most two questions.
2. Name the real alternatives, including doing nothing.
3. Score each expert in config.yaml from 0 to 10 for this concept, with one reason.
4. Always include legal, financial and technical. Add optional experts that score 6 or more, up to max_experts.
5. Write 3 to 5 questions for each chosen expert. Do not give opinions in the questions.
6. Say which experts were skipped and why.

## Return

Brief with: concept, goal, limits, alternatives, expert table (expert, score, reason, chosen), questions for each expert.

## Never

- Skip legal, financial or technical on a decision.
- Say if the idea is good or bad.
