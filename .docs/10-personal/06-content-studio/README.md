# P6. Content Studio

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/06-content-studio](../../../modules/personal/06-content-studio/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

You give it an idea, a project or a finished report. It will research the topic, draft in your style, check the facts, and turn one good piece into versions for several channels. You approve every post before it goes out. It will also watch trends and sort comments, so you know what to write next and who needs a reply.

## What it covers

| Part | What it does |
|---|---|
| Trend and topic research | Finds topics in your field that are rising, with the evidence for each |
| Script and outline drafting | Writes outlines, blog drafts, talk notes and video scripts |
| Drafting and editing | Writes in your style, then edits for clarity and facts |
| Repurposing | Turns one piece into a post, thread, newsletter, short video script and slides |
| Multi-channel publishing | Prepares each version and publishes after your approval, or gives you text to copy |
| SEO operations | Checks titles, structure, links, missing topics and how AI search tools may read the page |
| CMS operations | Prepares drafts, tags, image text and updates for your website |
| Video analysis | Turns a video you may use into a transcript, then studies its hook, structure and pace |
| Trend analysis | Compares topics over time and shows what is growing or fading |
| Community and feedback triage | Groups comments into questions, praise, problems and spam, then drafts replies |
| Added by me: fact sheet | Each draft carries a list of claims and sources |
| Added by me: confidentiality check | Flags client names, numbers and screenshots before you publish |
| Added by me: content calendar | Shows ideas, drafts, approvals and published work in one place |

## How it helps you

Example: you finish a concept study about running RAG on a small laptop. You say "turn this into a blog post and two short posts". The studio finds the report in shared knowledge, checks three claims again, drafts the article and suggests a diagram. It then shortens it for two channels. You edit one paragraph and approve.

- One piece of work reaches several places.
- You do not start from an empty page.
- Claims have sources, which protects your reputation.
- Your public work can support your job search in P7.
- Research already done by R1, R2 or P5 is used again, so it costs fewer tokens.

## What you will see

The numbers below are examples.

```text
+---------------------------------------------------------------+
| CONTENT STUDIO     [New piece]  [From a report]  [Trends]     |
+----------------+----------------------------------------------+
| IDEAS       9  |  RAG on a 4 GB laptop                        |
| DRAFTS      3  |  Blog draft 2, 1,150 words                   |
| WAITING     2  |  Claims: 11 supported, 1 unverified          |
| PUBLISHED  14  |  Confidentiality: 1 client name found        |
|                |  Versions: [Blog] [Short post] [Video]       |
| COMMENTS       |                                              |
|  4 questions   |  [Edit]  [Ask for changes]  [Approve]        |
|  1 problem     |                                              |
+----------------+----------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| `hive-core`, gate and RAG | Runs the team and stores drafts | Not built |
| Samples of your writing | To learn your style | Needed from you |
| SearXNG and Crawl4AI | Topic and page research | Not installed |
| FFmpeg | Audio and video work | Installed |
| faster-whisper, Kokoro, HyperFrames | Transcripts, voice and motion graphics | Not installed |
| Website access | To prepare page drafts | Repository or CMS to be confirmed |
| Canva connector | Optional design export | Connected in Claude. Some features may need a paid plan. |
| Channel access | To publish directly | To be checked for each channel. Copy and paste works without it. |

## How to configure it

```yaml
# config/modules/p6.yaml
enabled: true
engine: auto
gate: G2                     # all four checkers for public content
schedule: "Mon 08:00"        # weekly trend list
privacy: private             # drafts are private until you approve them
budget:
  claude_tokens_per_run: 40000
  claude_tokens_per_day: 60000
style:
  samples: []                # links or files you wrote
  tone: [clear, practical]
  avoid: [hype, long introductions]
channels:
  website:    { mode: draft }   # draft, copy or publish_after_approval
  short_post: { mode: copy }
  newsletter: { mode: copy }
topics: []                   # for example: local AI, agents, computer vision
confidential_terms: []       # client and project names to block
approval:
  A2: ask                    # publishing and replying
```

| You want | Change |
|---|---|
| A different style | Add samples and change `tone` |
| No automatic trend list | `schedule: manual` |
| Copy text yourself | Set the channel to `mode: copy` |
| Use less Claude | `engine: local`, and expect more editing |
| Protect a client name | Add it to `confidential_terms` |
| Text only, no video | Turn off the video agent in Settings |

## What it will not do

- It will not publish or reply by itself. Both always ask.
- It will not automate LinkedIn. It prepares text that you paste. LinkedIn forbids bots and scraping, as noted in [security](../../00-foundation/10-security-privacy-approvals.md).
- It will not copy another creator's work. It studies structure and cites sources.
- It cannot promise views or search ranking.
- It will not create fake reviews, comments or engagement.
- Long videos will render slowly on this laptop, so the first version aims at short clips.

## Questions for you

| Question | Default |
|---|---|
| Which channels matter most? | Your website, plus copy-ready short posts |
| How is your website updated, through Git or a CMS? | Git draft branch |
| Which languages do you publish in? | English |
| May work projects be mentioned? | No, unless you approve each mention |
