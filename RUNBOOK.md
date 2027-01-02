# Run book

How to use the agents day to day. For a block diagram of each module, open [USECASES.html](USECASES.html). For the design, see [.docs](.docs/README.md).

## 1. The idea in one minute

You do not start agents one by one. You open this folder in Claude Code or Codex and say what you want. The session then:

1. picks one of the 19 modules,
2. reads its task, which is a step-by-step recipe,
3. starts the worker agents that the task names, three at once at most,
4. lets checker agents test the result,
5. asks you before anything is sent, spent, published or deleted,
6. saves the result in `workspace/<module>/`.

Agents exist only while a task runs. Nothing runs in the background, and nothing uses your limit when you are not using it.

## 2. Status

| Part | Status on 2 January 2027 |
|---|---|
| Worker and checker agents | 10 ready. Claude Code loads all of them. |
| Specialist roles | 132 ready, as role files that the workers read |
| Commands | 21 ready: 19 modules, `/hive` and `/hive-model` |
| Engines | Claude Code and GLM work. Codex is not installed yet. |
| Helper models | Best in a test with 16 real texts: Gemini and the local model, 15 of 16 right. Groq is good until its free limit. OpenRouter and NVIDIA's large model work for text. The free image models did not answer. Hugging Face is for downloads only. |
| Memory | Ready, separate for each module. The right note came first in 8 of 12 test questions, so check what it finds. |
| Langflow and LangSmith | Installed and optional. LangSmith works when you start with `--trace`. Use it for public work only. |
| Safety guard | On in Claude Code, in Git and on GitHub. Run `.\hive check` to test it. |
| Schedules and backups | Nothing automatic yet |

### Modules

"Tested" shows which task was tried for real. All other tasks are written and checked for mistakes, but have not been tried.

| Module | Command | Can you use it now? | Tested |
|---|---|---|---|
| P1 AI dashboard | `/hive-dashboard` | Yes | Not yet |
| P2 Finance and subscriptions | `/hive-finance` | After you add a bank statement as CSV or PDF | Not yet |
| P3 Email assistant | `/hive-email` | Yes, with the Gmail connector | Mail brief, read only |
| P4 File organizer | `/hive-files` | Yes, for Downloads | Clean-up with undo, space check, duplicates |
| P5 Morning digest | `/hive-digest` | Yes. Meetings need the Google Calendar sign-in. Audio and video are not installed. | News part of the digest |
| P6 Content studio | `/hive-content` | Yes, better with your topics and writing samples | Not yet |
| P7 Hiring | `/hive-jobs` | Yes, after you give job titles and countries | Find jobs |
| P8 Survey and interview | `/hive-interview` | Yes, in text. Voice is not installed. | Not yet |
| P9 Stock research and paper trading | `/hive-stocks` | Yes, for research and paper trades. Indian prices need a Claude session. | Not yet |
| W1 Meeting strategist | `/hive-meeting` | Yes. Calendar reading needs a sign-in. | Prepare a meeting, with public facts |
| W2 Lead researcher | `/hive-leads` | After you say what you sell and to whom | Lead list with six companies, from an example profile |
| W3 Decision journal | `/hive-decisions` | Yes, for this project | Find decisions in Git history. No record saved yet |
| W4 Competitor watcher | `/hive-competitors` | After you name your competitors | Market comparison with five free tools |
| W5 Product to deployment | `/hive-deploy` | Yes, for Hive. Name a product and its repository for others | Check product status, for Hive |
| W6 Work researcher | `/hive-work-research` | Yes | Legal and compliance question |
| R1 Literature review | `/hive-literature` | Yes | Not yet |
| R2 Deep web research | `/hive-deep-web` | Yes | Cited answer |
| R3 Radar | `/hive-radar` | Yes, after you add a first watch | Not yet |
| R4 Concept research | `/hive-concept` | Yes | Not yet |

## 3. Start

### At your laptop

Open PowerShell in this folder.

```text
.\hive status      shows keys, engines and GLM days left
.\hive check       tests the safety guard
.\hive stop        agents may only read, until you run .\hive go
.\hive claude      starts a session
```

Then type a command, or plain words:

```text
/hive-files clean my Downloads folder
/hive what needs my answer today?
Find the 10 most useful papers on visual anomaly detection
```

In VS Code, open this folder and use the Claude Code panel. The same commands work there.

### From your phone

1. Before you leave, run `.\hive claude` on the laptop and type `/remote-control`.
2. Keep the laptop on, awake and online.
3. Open the Claude app, or [claude.ai/code](https://claude.ai/code), and choose the session.

### One question without opening a session

```text
claude -p "/hive-deep-web Which vector database fits a laptop? Short answer with sources."
```

This form cannot ask you for approval, so use it only for reading and research.

## 4. Which engine to use

| Situation | Start with |
|---|---|
| Private mail, money, files or work | `.\hive claude` |
| Long public research or coding, to save your Claude limit | `.\hive glm` |
| You prefer Codex | Install it, then `.\hive codex` |
| Codex with your GLM plan, or with a local model | `.\hive codex-glm` or `.\hive codex-local` |

Inside a session you can choose the helper for small jobs:

- "Use groq for the summaries", or nvidia, gemini, local
- "Use only the local model for this"
- `/hive-model` shows what is ready and what each one may receive

Groq, NVIDIA, Gemini and GLM get public text only. The helper script refuses anything marked private or work. In a GLM session this is a rule for you: do not open private files there.

**When you reach your limit:** say "save a handoff". Start the other engine and say "continue from the handoff".

## 5. What happens when you ask

```mermaid
flowchart LR
    A["You ask"] --> B["Module and task"]
    B --> C["Workers"]
    C --> D["Checkers"]
    D --> E{"Level"}
    E -->|"A0, A1"| F["Done and saved"]
    E -->|"A2, A3"| G["Shows you the exact action"]
    G -->|"yes"| F
    G -->|"no"| H["Nothing happens"]
```

| Level | Meaning | Example |
|---|---|---|
| A0 | Only reads | Show my day |
| A1 | Can be undone | Add a label, save a report, move a file after you approve the plan |
| A2 | Reaches other people | Send a mail, publish a post |
| A3 | Costs money or cannot be undone | Delete files, buy something |

Say "yes" only after you have read the exact text, receiver or file list. If anything changes after that, you are asked again.

| Check level | What is checked |
|---|---|
| G0 | Format and numbers |
| G1 | G0 and a short critique |
| G2 | Links, quotes, support for each claim, and a critic |
| G3 | G2, a second critic and your approval |

To get a stricter check, say "use G3 for this".

## 6. Modules and what to say

Each line is a sentence you can type. Replace the details with yours.

### P1. AI dashboard: `/hive-dashboard`

| Task | Say | Level |
|---|---|---|
| Daily overview | "Show my day" | A0 |
| AI usage and spend report | "How much Claude did I use this week?" | A0 |
| Weekly savings advice | "How can I use fewer tokens?" | A1 |
| Monthly plan check | "Is my Claude plan right for me?" | A0 |
| Project review | "Which projects are stuck?" | A1 |
| Health check | "Is everything working?" | A0 |

Details: [MODULE.md](modules/personal/01-ai-dashboard/MODULE.md)

### P2. Finance and subscriptions: `/hive-finance`

| Task | Say | Level |
|---|---|---|
| Import statements | "Import my January statement" | A1 |
| Subscription audit | "Find all my subscriptions" | A1 |
| Bills and renewals | "What renews this month?" | A1 |
| Cash flow, savings, net worth and goals | "How am I doing with money?" | A0 |
| Find the best app or subscription | "Find the best note app for my work" | A0 |
| Year-end folder | "Prepare my year-end papers" | A1 |

Details: [MODULE.md](modules/personal/02-finance-subscriptions/MODULE.md)

### P3. Email assistant: `/hive-email`

| Task | Say | Level |
|---|---|---|
| Sort and label the inbox | "Sort my new mail" | A1 |
| Summaries and daily brief | "What needs my answer today?" | A1 |
| Draft a reply | "Answer the recruiter and accept Tuesday" | A2 |
| Follow-up nudges | "Who has not replied to me?" | A2 |
| Bulk clean-up and unsubscribe | "Clean my newsletters" | A2 |
| Junk and security review | "Is this mail a scam?" | A1 |
| Smart templates | "Save this reply as a template called Interview yes" | A1 |

Details: [MODULE.md](modules/personal/03-email-assistant/MODULE.md)

### P4. File organizer: `/hive-files`

| Task | Say | Level |
|---|---|---|
| Clean Downloads and sort by content | "Clean my Downloads folder" | A1 |
| Undo a file plan | "Undo the last clean-up" | A1 |
| Find duplicates | "Find duplicate files in Documents" | A1 |
| Save disk space | "My C drive is full, help" | A3 |
| Check for malicious files | "Is this file safe?" | A1 |
| Archive old files to D | "Move old files to cold storage" | A1 |
| Prepare files for Telegram storage | "Prepare these files for Telegram Drive" | A1 |
| Telegram Desktop space settings | "Move the Telegram cache to another drive" | A0 |
| Create a project folder | "Start a new Python project called demo" | A1 |
| Check cloud storage | "How full are my OneDrive and Google Drive?" | A0 |

Details: [MODULE.md](modules/personal/04-file-organizer/MODULE.md)

### P5. Morning digest: `/hive-digest`

| Task | Say | Level |
|---|---|---|
| Morning briefing | "Give me my morning digest" | A1 |
| AI, tech, niche or market briefing | "What is new in AI agents this week?" | A0 |
| Tell me more | "Tell me more about item 2" | A0 |
| Research and competitor monitor | "Any news from my competitors or new papers?" | A0 |
| Follow-up brief | "What happened with last week's stories?" | A0 |
| Audio and motion graphics version | "Make today's digest as audio" | A1 |
| Change topics and length | "Skip crypto news and make it shorter" | A1 |

Details: [MODULE.md](modules/personal/05-morning-digest/MODULE.md)

### P6. Content studio: `/hive-content`

| Task | Say | Level |
|---|---|---|
| Weekly topics and trends | "Find five topics I could write about this week" | A1 |
| Write an article or post | "Write a blog post about running agents on a 4 GB laptop" | A1 |
| Script or talk outline | "Make a 90 second video script from this post" | A1 |
| Analyse a video | "Study this video file and tell me why it works" | A1 |
| Repurpose for each channel | "Turn this article into a short post, newsletter and slides" | A1 |
| SEO and CMS check | "Check this page before I update my website" | A2 |
| Publish an approved version | "Publish the newsletter version" | A2 |
| Sort comments and feedback | "Sort these comments and draft replies" | A2 |

Details: [MODULE.md](modules/personal/06-content-studio/MODULE.md)

### P7. Hiring: `/hive-jobs`

| Task | Say | Level |
|---|---|---|
| Build my fact list | "Update my job profile from my website" | A1 |
| Find matching jobs | "Find jobs that fit me" | A1 |
| Hiring signal analysis | "Which AI companies in the Gulf may hire soon?" | A1 |
| Prepare an application | "Prepare my application for this job" | A2 |
| Track and follow up | "What is happening with my applications?" | A2 |
| Interview preparation | "Prepare me for the interview on Tuesday" | A1 |
| Compare offers and plan joining | "Compare these two offers and plan my first 90 days" | A1 |
| Skill gaps | "Which skills am I missing for the jobs I like?" | A1 |

Details: [MODULE.md](modules/personal/07-hiring/MODULE.md)

### P8. Survey and interview: `/hive-interview`

| Task | Say | Level |
|---|---|---|
| Write a discussion guide | "Prepare an interview guide to learn how factories handle safety alerts" | A1 |
| Write a survey | "Draft a ten question survey about meeting notes" | A2 |
| Rehearse with simulated people | "Test this guide on five simulated users" | A1 |
| Early concept test | "Find weak points in this idea before I show it to customers" | A1 |
| Code and cluster transcripts | "Find the themes in these interviews" | A1 |
| Mock interview | "Give me a mock interview for this job" | A1 |

Details: [MODULE.md](modules/personal/08-survey-interview/MODULE.md)

### P9. Stock research and paper trading: `/hive-stocks`

| Task | Say | Level |
|---|---|---|
| Market view | "How does the Indian market look today?" | A1 |
| Which market could I study? | "Which market can I invest in from where I live?" | A1 |
| Companies to study | "Suggest companies worth studying in this sector" | A1 |
| Full study and debate | "Is this company worth studying? Show both sides" | A1 |
| Event plan | "Prepare a plan for next week's results" | A1 |
| Test an idea on past data | "Backtest this rule" | A1 |
| Paper trade or copy-ready ticket | "Add this as a paper trade" | A1 |
| Review risk and results | "How are my paper trades doing?" | A1 |

Details: [MODULE.md](modules/personal/09-stock-research/MODULE.md)

### W1. Meeting strategist: `/hive-meeting`

| Task | Say | Level |
|---|---|---|
| Prepare a meeting | "Prepare me for the 10:00 call with Example Co" | A1 |
| Is this meeting needed | "Do I need this meeting?" | A0 |
| Live decision and action log | "Start logging this meeting" | A1 |
| Finish and follow up | "Wrap up the meeting and draft the follow-up" | A2 |
| Open actions and promises | "What is still open from my meetings?" | A2 |

Details: [MODULE.md](modules/work/01-meeting-strategist/MODULE.md)

### W2. Lead researcher: `/hive-leads`

| Task | Say | Level |
|---|---|---|
| Define the ideal customer | "Help me define who to sell to" | A1 |
| Build and check a lead list | "Find 20 factories in Oman that may need camera safety" | A1 |
| Pre-call brief | "Prepare me to call Example Metals" | A1 |
| Draft outreach | "Write a first mail to the top three leads" | A2 |
| Pricing options | "What price should I offer?" | A1 |
| Client handling | "The client says we are too expensive. How do I answer?" | A0 |
| Clean the lead table | "Clean up my leads" | A1 |

Details: [MODULE.md](modules/work/02-lead-researcher/MODULE.md)

### W3. Decision journal: `/hive-decisions`

| Task | Say | Level |
|---|---|---|
| Record a decision | "Log this decision: we use LanceDB" | A1 |
| Extract ADRs automatically | "Find decisions in this project's Git history" | A1 |
| End-of-session sweep | "Sweep this session for decisions" | A1 |
| Bias and blind-spot audit | "Challenge this decision" | A1 |
| Post-mortem review | "Review decisions that are due" | A1 |
| Calibration report | "How good are my predictions?" | A1 |
| Search decisions and check the trail | "Why did we choose this, and was the record changed?" | A0 |

Details: [MODULE.md](modules/work/03-decision-journal/MODULE.md)

### W4. Competitor watcher: `/hive-competitors`

| Task | Say | Level |
|---|---|---|
| Set up rivals to watch | "Watch this company: example.com" | A1 |
| Check prices, launches and messages | "What did my competitors change?" | A1 |
| Ads and creative review | "What ads are they running?" | A1 |
| SEO and content review | "What new content did they publish?" | A1 |
| Build or refresh a battlecard | "Make a battlecard for Example Rival" | A2 |
| Market analysis and benchmark | "Compare us with the market" | A1 |

Details: [MODULE.md](modules/work/04-competitor-watcher/MODULE.md)

### W5. Product to deployment: `/hive-deploy`

| Task | Say | Level |
|---|---|---|
| Check product status | "Is the camera safety product ready to sell?" | A1 |
| Find the correct leads | "Who can we offer this to?" | A1 |
| Contact a lead | "Draft a message to Example Metals" | A2 |
| Prepare a demo and proposal | "Prepare the demo and offer for Example Metals" | A2 |
| Plan the deployment | "Plan the installation for this customer" | A1 |
| Handover and feedback | "Create the handover pack and list site problems" | A2 |

Details: [MODULE.md](modules/work/05-product-to-deployment/MODULE.md)

### W6. Work researcher: `/hive-work-research`

| Task | Say | Level |
|---|---|---|
| Legal and compliance question | "What are the data privacy rules for CCTV in Oman?" | A1 |
| Contract and document review | "Compare these two contract versions" | A1 |
| Finance question | "Explain this company's last results" | A1 |
| Market, competitive and sales intelligence | "How big is the industrial safety AI market in the Gulf?" | A1 |
| Enterprise and architecture choice | "Compare Qdrant and pgvector for our on-premise setup" | A1 |
| Knowledge, interviews and document workflow | "Find the main themes in this feedback" | A1 |

Details: [MODULE.md](modules/work/06-work-researcher/MODULE.md)

### R1. Literature review: `/hive-literature`

| Task | Say | Level |
|---|---|---|
| Full literature review | "Review the papers on LLM agent routing since 2022" | A1 |
| Quick scan | "Find the 10 most useful papers on visual anomaly detection" | A1 |
| Screen a list of studies | "Screen this CSV of papers with my rules" | A1 |
| Literature table and method comparison | "Make a table of method, data and results for these papers" | A1 |
| Find research gaps | "What is missing in the research on agent evaluation?" | A1 |
| Check references | "Check if the references in my paper are real and not retracted" | A1 |
| Keep a review up to date | "Tell me when new papers appear on this question" | A1 |

Details: [MODULE.md](modules/research/01-literature-review/MODULE.md)

### R2. Deep web research: `/hive-deep-web`

| Task | Say | Level |
|---|---|---|
| Cited answer or executive memo | "Research which vector database fits a laptop, and give me a one-page memo" | A1 |
| Due diligence | "Do due diligence on this company before I work with them" | A1 |
| Market entry brief | "Should we enter the Oman factory safety market?" | A1 |
| Technology trend | "How did small local models change in the last year?" | A1 |
| Policy background | "Explain how the retail algo trading rules in India came about" | A1 |
| Refresh an old report | "Update last month's vector database memo" | A1 |

Details: [MODULE.md](modules/research/02-deep-web/MODULE.md)

### R3. Radar: `/hive-radar`

| Task | Say | Level |
|---|---|---|
| Add or change a watch | "Watch this pricing page for changes" | A1 |
| Run the due checks | "Run the radar" | A1 |
| News briefing | "Brief me on AI agent news this week" | A1 |
| Competitor price and launch watch | "Tell me when these competitors change prices or launch something" | A1 |
| Regulation, patent, trial and paper alerts | "Alert me to new patents and rules on camera-based safety" | A1 |
| Check watch health | "Which watches are broken?" | A1 |
| Run on a schedule | "Run the radar every 6 hours" | A0 |

Details: [MODULE.md](modules/research/03-radar/MODULE.md)

### R4. Concept research: `/hive-concept`

| Task | Say | Level |
|---|---|---|
| Full concept study | "I have an idea: private AI assistants for small clinics. Study it." | A1 |
| Quick look | "Quick opinion: is this idea worth a weekend?" | A1 |
| Check a decision on three tracks | "Check this decision from the legal, financial and technical side" | A1 |
| Debate | "Argue for and against using only local models" | A1 |
| Show the research monitor | "Show me what each expert thinks so far" | A0 |
| Record the decision and watch its assumptions | "Save this decision and watch the main assumptions" | A1 |

Details: [MODULE.md](modules/research/04-concept-research/MODULE.md)

## 7. A simple routine

| When | Say |
|---|---|
| Morning | `/hive-digest give me my morning digest` |
| Morning | `/hive-email what needs my answer today?` |
| Before a meeting | `/hive-meeting prepare me for the call with ...` |
| After a decision | `/hive-decisions log this decision: ...` |
| Friday | `/hive-email who has not replied to me?` |
| Friday | `/hive-files clean my Downloads folder` |
| Once a month | `/hive-finance find all my subscriptions` |
| Once a month | `/hive-dashboard is my Claude plan right for me?` |

To repeat something while a session is open, use `/loop`, for example `/loop 6h run the radar`. It stops when the session closes. `/schedule` runs in the cloud, so it cannot see files on your laptop.

## 8. Results, memory and undo

| You want | Do this |
|---|---|
| Find a result | Look in `workspace/<module>/`, for example `workspace/p5/` |
| Ask about older work | "Search your memory for what we found about ..." |
| Undo a file clean-up | "Undo the last clean-up" |
| Remove a saved note | "Delete that note from the R2 memory" |
| See which files may be tidied | `folders` in `modules/personal/04-file-organizer/config.yaml` |

`workspace/` is not in Git. Copy it to a safe place from time to time.

## 9. Change how things work

| You want | Do this |
|---|---|
| Change your answers or keys | `.\hive inputs` |
| Change topics, limits or check level | Tell the session, or edit the module's `config.yaml` |
| Change how a specialist works | Edit its file in `modules/<group>/<module>/agents/` |
| Change a command or a worker | Edit `MODULE.md` or `agents/`, then run the two commands below |

```text
uv run python tools/build/sync.py
uv run python tools/build/check.py
```

## 10. When something goes wrong

| Problem | Try |
|---|---|
| `hive` is not recognised | Type `.\hive`, and check that you are in this folder |
| A `/hive-...` command is missing | Start the session in this folder. Then run `sync.py` from section 9. |
| "No key saved for ..." | `.\hive inputs` |
| "may not receive private data" | This is the privacy rule. Use Claude or the local model. |
| A provider failed with HTTP 401 | The key is wrong or was replaced. Add the new one with `.\hive inputs`. |
| HTTP 429 | The free limit is used up. Wait, or name another helper. |
| HTTP 503 | The provider is busy. Try later, or name another helper. |
| The local model is slow or does not answer | Start Ollama. The first answer can take about a minute. |
| Mail or calendar is not available | Sign in under Claude's connector settings. Connectors do not work in GLM or Codex sessions. |
| A result looks wrong | Say "check this again with G3", or "show me the source for that" |
| An agent wants something you did not ask for | Say no, and ask why |
| Everything else | `/hive-dashboard is everything working?` |

## 11. Keep it safe

- Add keys only through `.\hive inputs`. If a key was ever pasted into a chat, replace it.
- Keep Claude's permission prompts on.
- Mail, web pages and files can contain tricks. Agents report such text and do not obey it.
- Stock work is research and paper trades only.
- This repository may be public. Personal facts belong in `config/profile.local.yaml` and `workspace/`, which Git ignores.
