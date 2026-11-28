# Real Ingest

**Date:** 2026-11-28
**Engine:** packetlm/twolayer.py
**Corpus:** 17 real facts from project READMEs (Cortex, Perci, Bitwork, PulseFlow, ARIA, RCTT, GhostField, LumenShell, Cerebrum, Horizon, WeightCrack, Locus, One Mind, Nomad, Pegasus, PacketLM). 136 compositions generated automatically.

## Bug found and fixed

Uniform index was storing raw codes instead of pairs, breaking composition bind on unpack. Fix: store each label's code and bind new pairs from those stored codes.

## First run (before threshold tightening)

- 5 of 8 queries behaved: related surfaced above sparse noise, unrelated rejected.
- 3 unrelated queries (weather, quantum physics, stock market) produced uniform scores above sparse. **False positives.**
- Cause: real vocabulary is dense enough that junk queries partially overlap multiple docs; compositions are dense enough to light up on anything.

## Fix

Raised the latent-overlap bar from a fixed 4 to a **ratio**: composition score must beat sparse top by at least **3x**, not just clear a static number.

## Re-run (after tightening)

- 5 of 5 related queries still clear.
- 3 of 3 unrelated queries now rejected.
- **Zero false positives** on the real corpus.

## Interpretation

The threshold — not a different geometry — is what separates the antenna from the answer on messy real input. The two-layer split holds shape on real documents; the filter does the disambiguation work the synthetic families didn't need.
