# Paraphrase bridge

**Date:** 2026-11-28

## Change

If lexical rank is empty, expand the query through an explicit map (`packetlm/expand.py`) and rank again. Map is hand-written, not learned.

## Result

| Query | Result |
|-------|--------|
| thermal homeostasis | PulseFlow |
| what keeps the machine stable under heat | PulseFlow |
| how far from general intelligence | HORIZON |
| weather stock market | empty |

## Reading

Questions whose words are not in the facts can now hit, when the expansion map covers them. Unrelated still returns empty.

## Boundary

The map is finite and explicit. Unlisted paraphrases still fail. Not a general mind.
