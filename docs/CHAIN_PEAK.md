# Chain peak

**Date:** 2026-11-28

## What

`chain_peak` stops when a new surface no longer improves overlap with the original query.

## Smoke

Long spiral, query "what does the needle produce":

- r5_1|seed — 1062
- r1_0 — 1084 (peak)
- r4_0 — 1079 → stop

Steps: 3. Best: 1084.

## Reading

The walk can now stop on the most complete surface instead of continuing for length. Completeness peaked on the second hop and the third was worse, so it halted.

## Boundary

One query. Overlap with the query hash is the completeness proxy. Not a general mind.
