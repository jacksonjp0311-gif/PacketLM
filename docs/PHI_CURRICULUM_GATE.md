# Phi-Ratio Curriculum Gate

**Pre-registered before measurement.** Rule frozen in this doc.

## Hypothesis

A curriculum spaced at the golden-ratio overlap (each ring shares PHI_INV ≈ 0.618 of its base structure with the previous ring) teaches supervised pairs faster than a random-spacing curriculum of equal size, measured by hit rate on a cross-ring query.

## Mechanism

- Ring 0: fresh 256-bit base.
- Ring k: base = rotate-left(ring k-1 base, floor(256/phi)) XOR fresh 64-bit perturbation.
- Each ring: 8 supervised (question, answer) pairs.
- 5 rings default.

## Gate

- 10 seeds (101–110).
- Phi curriculum vs random curriculum, identical pair count, identical store.
- Query: last fact of the final ring, latent = its answer.
- Pass criterion: phi mean hit rate > random mean hit rate.
- Cost unit: operation count (overlap, bind, score). Wall-clock follow-up after sign clears.

## Boundaries

- Synthetic families only. No real-world corpus in this gate.
- Supervised pairs are exact (question, answer) bindings — not inferred compositions.
- The phi spacing is the single variable. Store geometry (sparse/uniform split, caps, thresholds) is held fixed from the two-layer mainline.
- Not a claim of general learning-to-learn. A claim about curriculum geometry affecting supervised-pair absorption.

## Result

(To be filled by the gate run.)
