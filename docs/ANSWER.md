# Answer

**Date:** 2026-11-28

## What

`PhiMind.answer(query)` runs `chain_peak` and returns the stored text of the best surface, not the label.

## Smoke

Query: "what does the needle produce"

Text: `Lily found a needle that can r1 i0 dress`

Peak surface: `r1_0`.

## Boundary

The text is a phi-variant of the seed, not generated language. It is readable. It is not a general answer. The system now emits words instead of only labels.
