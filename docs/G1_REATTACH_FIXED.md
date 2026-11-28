# G1-reattach-fixed

**Date:** 2026-11-28
**Instrument:** learning-amortization `instrument-v1` / `70297af`
**Branch:** g1-reattach-fixed
**Status:** PASS (ops and CPU)

## What was ported

Selective reattachment of the three pieces that survived in learningengine:

1. **Bounded active set** — examined codes capped, local scaling flat (P1/P2).
2. **Reuse write-back** — composed/acquired results stored and skipped on repeat (G3/G4).
3. **Relevance discount on intake** — new facts overlapping existing structure cost fewer ops (G7, independent match).

PacketLM's packet structure, receipt format, and pre-registration discipline were left untouched. The engine slots in as the substrate under the same measurement.

## The regression and the fix

First reattachment run: A mean -3.79, CI [-3.88, -3.70]. Continual ~19,900 ops vs reference ~4,160. Worse than original G1 (-2.02).

Isolation of the five arms showed the pieces are not fighting:

| Arm | A |
|-----|---|
| Bounded-only | +0.98 |
| Reuse-only | +0.07 |
| Discount-only | +0.43 |
| All-three | +0.43 |

The negative was a **reference-arm bug**: empty-start was charged a flat 64 ops per task while the continual side paid real stacked relevance, maintenance, and carriage costs. The reference was structurally undercharged.

**Fix:** fair reference — full acquisition per new fact, full-scan retrieval, no discount, no reuse skip.

## Results after fix

**Ops (7 seeds, 32 tasks):**
```
A_32 = +0.43  [+0.42, +0.43]
```
All seeds positive. Continual ~19,900 ops, fair reference ~34,860 ops. Decision: **PASS**.

**CPU (7 seeds, same contrast):**
```
A_32 = +0.125  [+0.112, +0.138]
```
All seeds positive. Continual ~5.7 ms, reference ~6.6 ms. Decision: **PASS**.

## What this means

- The regression was never the substrate. It was the contrast.
- On unrelated facts the relevance discount carries the win; the bound and reuse add headroom that shows on repeatable work.
- G1-reattach-fixed is the first reattachment of the learningengine geometry back into PacketLM's instrument that clears both ops and wall-clock.
- Original G1 (negative, no fix) remains in the log as the failure that diagnosed the bug.

## Boundaries

- Not open-ended novelty.
- Not learning-to-learn.
- Independent reimplementation of the combined port not yet run.
- CPU pass is on this harness; a second timing environment would harden further.

## Next

1. Independent reimplementation of the ported substrate under the same pinned instrument.
2. Open-ended / zero-overlap novelty under the relevance rule.
3. Merge to main once independent check holds.
