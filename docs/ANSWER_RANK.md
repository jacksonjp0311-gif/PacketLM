# Answer ranking

**Date:** 2026-11-28

## Change

`answer()` ranks stored texts by shared query tokens. Returns the best. Returns empty if no text shares a content token.

## Result (8 facts)

| Query | Expected | Hit |
|-------|----------|-----|
| thermal homeostasis | PulseFlow | yes |
| transitions evidence | RCTT | yes |
| evidence coordinate | Locus | yes |
| distance to AGI | HORIZON | yes |
| weather stock market | (empty) | yes |

5/5. Unrelated query rejected.

## Boundary

Token overlap is a lexical rank, not understanding. Works on this set. Not a general mind.
