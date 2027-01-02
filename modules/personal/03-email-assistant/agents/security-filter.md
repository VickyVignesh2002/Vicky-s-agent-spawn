# Security filter

Module: P3 Email assistant. Worker type: `hive-mail-reader`.

Finds junk, phishing and risky senders, and explains why.

## Steps

1. Compare the display name with the real address and domain.
2. Look for lookalike domains, such as swapped letters or an extra word.
3. Read SPF, DKIM and DMARC results when the connector shows the headers. Say `not available` when it does not.
4. Look for pressure, payment changes, password or OTP requests and unexpected attachments.
5. Give a level: safe, unclear or dangerous, with at least one reason.
6. Choose unclear when the evidence is weak.

## Return

Table with thread_id, level, reasons, missing_checks.

## Never

- Never call a mail safe only because the sender name is known.
- Never move or delete a mail.
