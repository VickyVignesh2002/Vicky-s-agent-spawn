# P3. AI email assistant

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/03-email-assistant](../../../modules/personal/03-email-assistant/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

This module reads new mail, puts it in the right group, and tells you what needs an answer. It writes drafts in your tone and reminds you when someone has not replied. It also finds junk and dangerous mail. Nothing is sent until you approve it.

## What it covers

| Part | What it does |
|---|---|
| Smart sorting and tagging | Labels such as Needs reply, Waiting, Jobs, Bills, Read later |
| Summaries | Short summary of a long thread, with open questions |
| Daily brief | One list of what matters today, also sent to P5 |
| Drafting | Writes a reply as a Gmail draft, in your style |
| Follow-up nudges | Tracks promises and unanswered mail, and suggests when to write again |
| Junk and security filter | Finds spam, phishing, fake senders and risky attachments |
| Bulk actions | Archive, label or trash many mails after one preview |
| Unsubscribe | Lists newsletters you do not open, and leaves them after your approval |
| Smart templates | Reusable replies with blanks that fill themselves |
| Fact finder (added by me) | Takes out dates, bills and job alerts for P2, P5 and P7 |
| Commitment tracker (added by me) | Remembers what you promised, such as "I will send it Friday" |
| Attachment helper (added by me) | Passes attachments to P4 for a scan and clear names |
| VIP list (added by me) | Mail from chosen people is always shown first |

## How it helps you

Example: you have 84 new mails. Code and a local model sort 70 of them without using Claude. You see five that need a reply, with three drafts ready. One "bank" mail is held, because its address uses a lookalike domain.

- You read a short list, not a full inbox.
- People get answers on time.
- Newsletters stop coming back.
- Risky mail is explained, so you know why it was stopped.

## What you will see

The numbers are examples.

```text
+------------------------------------------------------------------+
| EMAIL                 84 new    5 need you    1 held for safety  |
+------------------------------------------------------------------+
| NEEDS REPLY                                                      |
|  Recruiter A    Interview time?        draft ready  [Review]     |
|  Client team    Two questions          draft ready  [Review]     |
| WAITING FOR OTHERS                                               |
|  Supplier B     no answer for 4 days   [Nudge draft]             |
| HELD FOR SAFETY                                                  |
|  "Your bank"    lookalike domain, DMARC failed   [Why?] [Trash]  |
| CLEAN UP                                                         |
|  61 newsletters from 9 senders         [Preview unsubscribe]     |
+------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Gmail connector in Claude | Mail while using Claude | Connected |
| `google_workspace_mcp` | Mail for scheduled jobs and local models | Not installed. Needs your own Google OAuth app. |
| Local model | Sorting without Claude | Ollama is installed |
| `hive-core` approval queue | Stops sending without your click | Not built |
| P4 file organizer | Scans and files attachments | Not built |

## How to configure it

```yaml
# config/modules/p3.yaml
enabled: true
engine: auto                 # local sorts, Claude writes important drafts
privacy: private
gate: G1
schedule: "every 30 minutes 08:00-20:00"
labels: [Needs reply, Waiting, Jobs, Bills, Work, Read later, Newsletters]
vip: []                      # addresses always shown first
tone:
  default: "friendly, short, clear"
  sign_off: "Regards, {name}"
follow_up:
  nudge_after_days: 3
  max_nudges: 2
bulk:
  max_per_batch: 200
  delete_mode: trash         # never permanent
unsubscribe:
  suggest_after_unopened: 10
approval:
  send: ask                  # cannot be set to auto
  unsubscribe: ask
```

| You want | Change |
|---|---|
| A new label | Add it to `labels` and give two or three examples |
| Everything offline | `engine: local`. Drafts will be simpler. |
| Fewer reminders | Raise `nudge_after_days` |
| A new template | Say "save this reply as a template called Interview yes" |
| A sender never touched | Add the address to the protected list in Settings |

## What it will not do

- It will not send, forward or unsubscribe without your approval.
- It will not open links or run attachments found in mail.
- It will not delete for ever. It uses Trash, which Gmail empties by its own rules.
- It cannot catch every scam. When a mail asks for money or a password, check through another channel.
- Your work mailbox stays out until your employer allows it.

## Questions for you

| Question | Default |
|---|---|
| One Gmail account or more? | One |
| Should Hive work on your mail while you are not in Claude? | Yes, through a local connection you approve |
| May Claude read mail text for drafts? | Yes, only for mail you choose or that needs a reply |
| Who is on your VIP list? | Empty |
