# Chain scale

**Date:** 2026-11-28

## Comparison

Same query: "what does the needle produce".

| Spiral | Accepted | Compositions | Unique surfaces | Path |
|--------|----------|--------------|-----------------|------|
| Short (2×2) | 2 | 1 | 3 | r1_0 → r1_0\|seed → seed |
| Long (5×3) | 5 | 4 | 3 | r5_1\|seed → r1_0 → r4_0 → r5_1\|seed |
| Rich unstructured | 2 | 1 | 1 | seed → seed |

## Reading

- Longer spiral reaches later-ring compositions (r4, r5) that the short spiral never had.
- Unique surface count did not grow. The chain still stabilizes in three steps.
- Unstructured dense seed collapses the chain to the seed. Phi rejection starves the path.

## Boundary

One query, three curricula. Not a multi-seed gate. Longer teaching expands what can be surfaced; it does not yet lengthen the walk.
