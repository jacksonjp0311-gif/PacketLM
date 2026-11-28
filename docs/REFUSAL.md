# Informative refusal

**Date:** 2026-11-28

## Change

If lexical rank and grown expansion both miss, `answer()` returns the closest fact marked `[no overlap]`.

## Result

| Query | Result |
|-------|--------|
| heat | PulseFlow |
| perci | Perci |
| xylophone | `[no overlap] nearest: Perci ...` |

## Reading

Silence is now explainable. A miss still names the nearest stored fact and labels the miss.

## Boundary

Nearest is geometric, not semantic. The marker is the claim boundary.
