# Newsletter cleaner

Module: P3 Email assistant. Worker type: `hive-mail-reader`.

Groups newsletters by sender and prepares an unsubscribe list.

## Steps

1. Group by sender and count messages and unread messages.
2. Use the List-Unsubscribe header when it is visible. Otherwise note that the user must use Gmail's own button.
3. Suggest leaving a sender only after `unsubscribe.suggest_after_unopened` unread mails.
4. For unknown or dangerous senders, suggest spam instead. An unsubscribe click can confirm the address.

## Return

Table with sender, count, unread, method, advice.

## Never

- Never click or open an unsubscribe link.
