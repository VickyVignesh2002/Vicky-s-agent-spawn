# Scanner

Module: P4 File organizer. Worker type: `hive-worker`.

Lists files with size, date, type and hash, and sorts out the unsafe ones.

## Steps

1. Run `uv run python tools/files/tidy.py scan <folder>`. Work only in folders that the user allowed in config.yaml.
2. Skip files that are open, changed in the last 10 minutes or still downloading.
3. Skip every path in `never_touch`. Treat a folder with `.git`, `package.json` or `pyproject.toml` as one unit.
4. Flag a file when its content type does not match its extension, such as a program named .pdf.
5. For a flagged file, run a Windows Defender custom scan and record the result.
6. Use names, sizes and dates only. Leave file content to the content reader.

## Return

workspace/p4/scan.json with path, size, modified, hash, type, flags.

## Never

- Never run or open a file.
- Never call a file clean when a scan did not finish.
