# P8. Survey, Interview and Synthetic Research

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/08-survey-interview](../../../modules/personal/08-survey-interview/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

This module helps you ask good questions and understand the answers. It will write surveys and interview guides, practise them with simulated people, and group real answers into themes with quotes. It also runs mock interviews with voice, so you can practise before a real one.

Simulated people are for rehearsal only. Their answers are never evidence about real people.

## What it covers

| Part | What it does |
|---|---|
| Discussion guides | Writes an interview plan with opening, main questions, follow-ups and closing |
| Questionnaires | Drafts surveys and removes leading, double or confusing questions |
| Coding | Marks parts of real transcripts with clear labels from a codebook |
| Clustering transcripts | Groups similar answers and shows the quotes behind each theme |
| Simulation | Creates invented respondents to test a guide before you meet real people |
| Early concept tests | Finds weak points in an idea, then writes questions for real people |
| Mock interviews | Acts as an interviewer by voice or text, then gives feedback |
| Synthesis | Writes findings with counts, quotes, disagreements and limits |
| Added by me: consent helper | Prepares a consent text and records what each person agreed to |
| Added by me: name removal | Replaces names and contact details before analysis |
| Added by me: sample check | Warns when there are too few people to support a claim |

## How it helps you

Example: you have an interview on Thursday. P7 sends the job and your confirmed facts. P8 asks eight questions by voice, one at a time, with follow-ups. Afterwards it shows that two answers had no result, one was too long, and one example was strong. You repeat only the weak ones.

Second example: you spoke with seven shop owners about an idea. P8 groups their answers into four themes and shows who said what. It also says that seven people are not enough to state a percentage for the market.

- You find bad questions before you waste real people's time.
- Every theme links back to real quotes.
- You can practise difficult interviews in private.
- Audio stays on your laptop, because speech is processed locally.

## What you will see

The numbers below are examples.

```text
+---------------------------------------------------------------+
| INTERVIEW AND RESEARCH   [New guide] [Mock interview] [Study] |
+---------------------------------------------------------------+
| MOCK: AI Engineer                        Question 4 of 8      |
| "Tell me about a system that failed at a client site."        |
| [ Recording 01:12 ]   [Pause]  [Next]  [Stop]                 |
|                                                               |
| LAST ANSWER    Clear: 4/5   Specific: 2/5   Length: 1m 50s    |
| Try: say what changed after your fix, with one number.        |
+---------------------------------------------------------------+
| STUDY: Shop owners     Real people: 7    Simulated: 5 (apart) |
| Theme: "Stock counts take too long"      5 of 7 people        |
+---------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| `hive-core`, gate and RAG | Runs the team and stores studies | Not built |
| faster-whisper | Speech to text on the laptop | Not installed |
| Kokoro | Voice of the interviewer | Not installed |
| TinyTroupe | Simulated respondents | Not installed. Use with local models must be tested. |
| P7 facts and job text | Realistic mock interviews | Not built |
| Real transcripts or survey exports | Real findings | You provide them, with consent |
| A microphone | Voice practice | To be checked |

## How to configure it

```yaml
# config/modules/p8.yaml
enabled: true
engine: auto
gate: G2
schedule: manual
privacy: private
budget:
  claude_tokens_per_run: 40000
  claude_tokens_per_day: 60000
mock_interview:
  voice: true
  questions: 8
  style: realistic          # friendly, realistic or tough
  feedback: after_each      # after_each or at_the_end
synthetic:
  enabled: true
  respondents: 5
  label: "SIMULATED, NOT EVIDENCE"   # cannot be removed
recordings:
  require_consent: true     # cannot be turned off for other people
  delete_audio_after_days: 30
minimum_people_for_percentages: 30
```

| You want | Change |
|---|---|
| Text only | `voice: false` |
| A harder interview | `style: tough` |
| Save Claude tokens | `engine: local`. Feedback will be simpler. |
| Delete audio at once | `delete_audio_after_days: 0` |
| No simulated people | `synthetic.enabled: false` |

## What it will not do

- It will not mix simulated answers with real ones or count them in findings.
- It will not record another person without a saved consent entry.
- It will not help you secretly during a real interview. It is for practice and review.
- It will not turn a few interviews into claims about a whole market.
- It cannot judge your voice, accent or personality fairly, so it scores only content, structure and length.
- It will not contact participants without your approval.

Simulated respondents tend to sound agreeable and average, and they can repeat bias from the model. Use them to improve your questions, not to decide if people want something.

The number 30 in the settings is a simple caution point that I chose. It is not a rule that makes a sample reliable. That also depends on how people were selected.

## Questions for you

| Question | Default |
|---|---|
| What will you use first, mock interviews or studies? | Mock interviews |
| Which languages should voice support? | English first. Tamil would need a test. |
| May audio be kept? | 30 days, then deleted |
| Do you have real transcripts already? | No |
