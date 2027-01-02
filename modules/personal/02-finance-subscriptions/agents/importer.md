# Statement importer

Module: P2 Finance and subscriptions. Worker type: `hive-worker`.

Turns CSV and PDF statements into one clean table.

## Steps

1. Work only on files in workspace/p2/statements/. Process them with a Python script, and do not print whole rows into the chat.
2. Map columns to date, text, amount, currency and account nickname. Ask when a column is unclear.
3. Remove account, card and phone numbers. Keep the last two digits only when two accounts need to be told apart.
4. Skip rows that were already imported. Compare date, amount, text and account.
5. Check that opening balance plus rows equals closing balance.
6. Stop that statement when the balance does not match, and list the unclear rows.

## Return

Rows added to workspace/p2/money.sqlite table transactions, plus an import report with file, rows, skipped, balance_ok.

## Never

- Never send a statement or a row to a cloud model.
- Never guess a missing amount.
