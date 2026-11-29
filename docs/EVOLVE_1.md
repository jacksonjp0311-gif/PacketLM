# Evolution step 1

**Date:** 2026-11-29

## Done

- `answer()` uses uniform overlap only to re-rank texts that already share a token.
- Zero lexical overlap is always `[no overlap]`. Geometry does not invent a hit.
- `fed_load.py` reads `data_claims*.jsonl` from a federation checkout when present.
- `claim_feed` prefers checkout, falls back to the 6-claim slice, and records which source it used.

## Smoke

| Query | Result |
|-------|--------|
| Nernst valence | Bioelectric Nernst claim |
| equilibrium from one voltage | Ion / membrane claim |
| charge moving across a barrier | `[no overlap]` |
| xylophone | `[no overlap]` |

Source this run: literals (no checkout on the runner).

## Not done

Full corpus still requires a local federation checkout. Plan in `docs/PLAN_EVOLVE.md`.
