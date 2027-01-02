# Run on a schedule

Module: R3 Radar. Highest action level: `A0`.

Say: "Run the radar every 6 hours"

## Needs

- Claude Code open for /loop, or a cloud task through /schedule

## Steps

1. main: explain the choice. /loop works while the session is open. /schedule runs in the cloud and cannot see files on this laptop.
2. main: warn that each run uses the Claude limit.
3. you: choose, and type the command yourself.

## Output

The exact command to use, such as /loop 6h run the radar.

## Done when

- You know that nothing runs while the laptop is off
