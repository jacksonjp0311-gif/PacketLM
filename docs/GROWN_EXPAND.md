# Grown expansion

**Date:** 2026-11-28

## Change

`grow()` aliases each fact label to its distinctive tokens and each token back to the label. `answer()` uses that table when lexical rank is empty.

## Result

| Query | Result |
|-------|--------|
| thermal homeostasis | PulseFlow |
| what keeps the machine stable under heat | PulseFlow |
| tell me about perci | Perci |
| neuro-symbolic assistant | Perci |
| weather stock market | empty |

## Reading

Paraphrases that use a label or a distinctive stored token now hit without a hand entry. Unrelated still empty.

## Boundary

Growth is aliasing, not learning new meanings. Tokens never seen in any fact still fail.
