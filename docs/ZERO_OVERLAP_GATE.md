# Zero-Overlap Gate

**Date:** 2026-11-28
**Engine:** packetlm/twolayer.py (scaled: 4096-bit codes, 512 dims, 25% sparsity, active cap 64)
**Claim threshold:** composition must beat sparse top by 3x AND clear latent bar of 4.

## Setup

Facts built from a fresh base code with zero shared bits against anything stored. Two families. Query for a latent that overlaps nothing in the store. 30 seeds.

## Results

- Sparse layer scored **zero on every query** — no activation. Correct behavior for zero overlap.
- Uniform layer scored the composition at **4–6** against the latent. Above zero, far below the 19–21 range seen on related families.
- **Hit rate: 0/30.** No composition cleared the 3x ratio or the latent bar.

## Interpretation

The composition carries a faint structural trace even through zero-overlap seeds, but it is not enough to survive verification. The relational index needs an overlap surface. When there is none, it produces a weak signal that does not clear the threshold.

This is a measured negative, not a crash. The architecture fails cleanly on zero-overlap novelty.

## Boundary

Zero-overlap inference is unproven. The two-layer design is characterized as: strong on related intake and composition, silent on unrelated lookup, weak-but-not-broken on zero-overlap inference.
