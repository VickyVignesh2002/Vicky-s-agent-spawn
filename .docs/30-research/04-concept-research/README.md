# R4. Personal Concept Research

> **Update, 1 January 2027:** this module now exists as agent files in [modules/research/04-concept-research](../../../modules/research/04-concept-research/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

You bring any idea, even a rough one. The module decides which experts are needed, starts them, and lets them work at the same time. They argue, a critic attacks the result, and you get a clear decision memo. You can open every layer and see what each one thought, with its pros and cons.

## What it covers

| Part | What it does | Source |
|---|---|---|
| Any concept | Turns a rough idea into a clear question you can correct | Your list |
| Spawning the right agents | An expert gate picks only the experts that help | Your list |
| MoE | Uses a mixture of expert agents, and a mixture-of-experts model for some steps | Your list |
| Each layer explained | Shows planner, experts, debate, synthesizer and critic, each with pros and cons | Your list |
| Research monitoring | Live view of steps, tokens, sources and disagreements | Your list |
| Planner, specialists, synthesizer | The basic team for each concept | Your list |
| Legal, financial and technical tracks | These three always run side by side on a decision | Your list |
| Debate | One side argues for, one against, and a judge decides what remains open | Added by me |
| Go or no-go tests | States what result would make you continue or stop | Added by me |
| Cheapest next test | Suggests the smallest experiment that would teach you the most | Added by me |
| Handoff to Decision Journal | Sends the memo to W3, so you can check later if it was right | Added by me |
| Watch the assumptions | Asks R3 to alert you if a key fact changes | Added by me |

## How it helps you

Example: you write, "A subscription that installs private AI assistants for small clinics."

1. The planner restates it and asks one question: which country first?
2. The expert gate picks legal, financial, technical, market and healthcare. It explains why it skipped the others.
3. The technical expert likes it, and the legal expert raises patient data rules. Both show their sources.
4. The debate shows that the real risk is support cost, not technology.
5. You get "Go, if three clinics agree to a paid trial" with a small test plan.

Benefits:

- You see strong points and weak points early, before spending money or months.
- You learn why the answer is what it is, not only the answer.
- Experts run side by side, so one weak view does not control the result.
- Old studies are saved and reused when a similar idea comes up.

## What you will see

The numbers are examples.

```text
+--------------------------------------------------------------------+
| CONCEPT: private AI assistants for small clinics                    |
| Mode: (Full study) Quick look  Debate only     Tokens 58k of 90k    |
+----------------+-------------+---------------+----------+----------+
| LAYER          | STATE       | VIEW          | SOURCES  | STRENGTH |
| Planner        | done        | 5 experts     | -        |          |
| Legal          | done        | Caution       | 6        | medium   |
| Financial      | working 60% | ...           | 3        |          |
| Technical      | done        | For           | 5        | high     |
| Market         | done        | For, unsure   | 4        | low      |
| Healthcare     | waiting     |               |          |          |
| Debate, critic | waiting     |               |          |          |
+----------------+-------------+---------------+----------+----------+
| Legal  PROS: clear rules exist      CONS: patient data, contracts   |
| [Ask this expert]  [Add expert]  [Stop]  [Change budget]            |
+--------------------------------------------------------------------+
```

The console shows each expert's conclusions, evidence and doubts. It does not show a model's hidden reasoning, because that is not a reliable record.

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Phase 0 core | Jobs, RAG, gate and console | Not built |
| R2 deep web | Experts use it to find evidence | Not built |
| R1 literature | Evidence from papers | Not built |
| W3 Decision Journal | Saves the final decision | Not built, the memo is kept in R4 until then |
| R3 radar | Watches the key assumptions | Not built, optional |
| Claude | Planner, experts, judge | Ready |
| Local MoE model | Evidence sorting and critic backup | Not downloaded |

## How to configure it

```yaml
# config/modules/r4.yaml
enabled: true
engine: auto
gate: G2
schedule: manual
privacy: private               # your ideas stay with Claude and local models
default_mode: full             # quick, full, debate
always_run: [legal, financial, technical]
optional_experts: [market, user, security, operations, ethics, domain]
max_experts: 6
parallel_experts: 3            # the rest wait their turn
show_layers: true
debate:
  enabled: true
  rounds: 2
decision:
  require_kill_criteria: true
  send_to_w3: ask              # ask or auto
watch_assumptions: ask
budget:
  claude_tokens_per_run: 90000
```

| You want | Change |
|---|---|
| A fast opinion | Choose `quick`. It uses three experts and no debate. |
| Another expert, such as agriculture | Press **Add expert**, or say it in plain words |
| Less Claude use | Lower `max_experts` and set `debate.rounds: 1` |
| Stronger checking | `gate: G3` |
| Keep an idea fully offline | Pick Local only. Results will be weaker and have no new web evidence. |

## What it will not do

- It cannot predict the future. It shows evidence, assumptions and doubts.
- Expert agents are not licensed professionals. Legal, tax and medical points need a qualified person before you act.
- Several agents built on the same model can share the same blind spot. Agreement between them is not proof.
- It uses more Claude tokens than most modules, so it never runs on a schedule.
- It does not start building, buying or contacting anyone.

## Questions for you

| Question | Default |
|---|---|
| What kind of concepts will you bring most? | Product and business ideas in AI |
| Which country's rules come first? | Ask for each concept |
| How much risk do you accept in a new idea? | Medium, small tests before large spending |
