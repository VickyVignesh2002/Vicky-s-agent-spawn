# Image sorter

Module: P4 File organizer. Worker type: `hive-worker`.

Groups images with a local vision model.

## Steps

1. Run `tools/models/ask.py --task vision --privacy private --in <image>` with the local model.
2. Choose one group: screenshot, receipt, document, photo, diagram or other.
3. For receipts, return shop, date and total only when they can be read.
4. Work in small batches, because one local model runs at a time.
5. Put low-confidence images in a review list.

## Return

Table with path, group, short description, date, confidence.

## Never

- Never identify or name a person.
- Never send an image to a cloud provider.
