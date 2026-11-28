# Two-Layer Gate

**Date:** 2026-11-28
**Branch:** g1-reattach-fixed
**Module:** `packetlm/twolayer.py`

## Design

Split-brain store. Two geometries, two jobs:

- **Sparse layer** — intake and bounded lookup. Relevance-discounted ops, active cap 64. Does not reason.
- **Uniform layer** — XOR compositions preserving relational echo. Not cheap, but structure-preserving. Does not pretend to be.

## Scaled parameters

| Parameter | Value |
|-----------|-------|
| Code size | 4096 bits |
| Dimension | 512 |
| Sparsity | 25% (128 active bits) |
| Active cap | 64 |

## Gate

Curriculum: needle/sew/cloth family (5 facts). Two compositions written back.
Query: "what does sewing produce" against held-out latent "sew cloth".
Pass criterion: composition-to-latent overlap beats sparse-to-latent overlap in >= 90% of seeds.

## Result

```
seeds: 30
hits: 30
hit_rate: 1.0
pass: true
```

All 30 seeds positive. Sample: composition scored 6 against latent, sparse top scored 2.

## What this is

First capability result in the project, not a cost result. The uniform index surfaces an answer the sparse layer cannot see. 100% hit rate at 64x the bit space of the toy run.

## What this is not

- Not tested at thousands of compositions.
- Not tested on genuinely distant / orthogonal novelty.
- Not independently reimplemented.
- Not a claim of general reasoning.

## Claim boundary

On this family and seed range, the two-layer split produces reliable inference above sparse noise at scale.
