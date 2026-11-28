# Chain prefers unseen

**Date:** 2026-11-28

## Change

`chain(..., prefer_unseen=True)` skips surfaces already on the path.

## Result

| Spiral | Revisit unique | Unseen unique |
|--------|----------------|---------------|
| Short | 3 | 6 |
| Long | 3 | 6 |

Prefer-unseen doubled the walk. Long spiral path reached `r5_2|seed` as well as earlier rings.

## Boundary

Walk length increased by avoiding repeats, not by new reasoning. Surfaces are still stored labels. Not a multi-seed gate.
