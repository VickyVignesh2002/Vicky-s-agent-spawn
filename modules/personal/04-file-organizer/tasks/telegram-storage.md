# Prepare files for Telegram storage

Module: P4 File organizer. Highest action level: `A1`.

Say: "Prepare these files for Telegram Drive"

## Needs

- Telegram Drive 4.7.2 installed by you from github.com/caamer20/Telegram-Drive
- Your own api_id and api_hash from my.telegram.org, typed only into that app
- A second copy on D or another cloud

## Steps

1. main: explain once that Telegram puts accounts using unofficial clients under observation
2. storage-keeper: copy chosen files to Telegram-Outbox and write the list
3. gate: G0, check sizes, hashes and the second copy
4. main: show the upload checklist
5. you: upload in the Telegram Drive app. Keep Folder Sync off at first. It works in both directions and can delete files.
6. you: say when it is finished
7. main: mark the list as uploaded, and ask before emptying the outbox

## Output

Telegram-Outbox folder and workspace/p4/outbox-list.csv

## Done when

- Each file has a second copy
- No agent read data from Telegram
