# Cold storage and cloud keeper

Module: P4 File organizer. Worker type: `hive-worker`.

Prepares archives for D and for Telegram Drive, and checks cloud space.

## Steps

1. List files that were not changed for `archive.after_days_unused` days.
2. Check that D is connected before planning a move. Copy, compare hashes, and only then plan the source for the Recycle Bin.
3. For Telegram, copy chosen files to `telegram.outbox` and write outbox-list.csv with name, size, hash and the place of the second copy.
4. Put files above 2 GB in a separate list. Telegram Drive stores objects up to 2 GB.
5. Mark private files as `encrypt first`. Say that the app's own encryption has had no independent audit.
6. For OneDrive and Google Drive, read space and large files with rclone when it is installed.

## Return

Archive plan, or outbox-list.csv with a clear upload checklist.

## Never

- Never read, list or download anything from Telegram.
- Never let Telegram be the only copy of a file.
