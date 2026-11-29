# Deterministic acceptance

**Date:** 2026-11-28

## Change

Ratio band removed. Accept if overlap ≥ 8, else reject. Same facts always produce the same store.

## Check

20 runs, same six facts, same six queries. Unique answer tuples: 1.

All expected hits (PulseFlow, Locus, HORIZON, Perci). Unrelated returns `[no overlap]`.

## Reading

The answer path no longer depends on which seed you drew. Contents are fixed by the facts.
