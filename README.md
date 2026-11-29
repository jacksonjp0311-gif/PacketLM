# PacketLM

PacketLM is a governed retrieval-composition engine. Knowledge lives in sparse binary codes. A uniform layer binds pairs into compositions. A query activates what matches; the rest stays closed.

It is not a transformer. It is not a general mind. It answers from what it was taught, refuses what it wasn't, and does both the same way every time.

## What it does

- **Stores** facts as sparse codes with a seed-invariant overlap floor (deterministic acceptance — same facts, same store).
- **Binds** pairs into uniform compositions that preserve relational structure.
- **Answers** by shared words, then by aliases grown from taught facts, then by domain-scoped distinctiveness ranking.
- **Scopes** competition with human-provided domains and subdomains so cross-talk dies before ranking fires.
- **Refuses** honestly — names the nearest fact and marks `[no overlap]` instead of guessing.
- **Cites** — every federation-sourced answer carries the source path you can open.
- **Evokes** — search-before-build: query the mind, pin the evidence, only then do new work.

## Federation feed

ATLAS Federation (`jacksonjp0311-gif/ATLAS-FEDERATION`) is the knowledge source — 24 scientific domains, ~640 structured claims ingested across Bioelectric, Compiler Design, Signal, Neural Architectures, OS Internals, Cryptographic Protocols, Distributed Systems, Network Stacks, Database Optimization, Software Design Patterns, Manufacturing, Mathematics Physics, Computer Vision, Control, Causal, Energy, Chemistry, Measurement, Language, and Cymatics.

Claims carry text, assumptions, limitations, evidence gaps, uncertainty, and provenance. The engine points at claims, not just files.

**Cross-domain digestion test:** Bioelectric claims surfaced on Signal queries with no shared vocabulary — membrane-potential structure mapped onto signal-boundary questions. 7 of 20 cross-domain pairs transferred. Transfer follows shared physical substrate, not shared words.

## Measured results

| Stage | Store size | Mean accuracy | Perfect seeds |
|-------|-----------|--------------|--------------|
| 8 real project facts | 8 | 0.94 | 26/30 |
| 50 facts + domain scope | 50 | 0.96 | 28/30 |
| 200 facts + flat domains | 200 | 0.71 | 9/30 |
| 200 facts + subdomains | 200 | 0.78 | 17/30 |
| Federation claims | ~640 | 11/11 gate | — |

**What survived independence:** bounded retrieval, reuse, relevance-weighted intake, the two-layer split.

**What failed independence:** phi-spacing as a growth law (separated in one harness, gone under pinned hash), combined greater engines, fixed-pool novel composition.

**What added nothing:** derived-packet write-back (11 packets, zero net accuracy gain), geotransform router (0.62 train, 0.40 held-out).

## Governance

- Every keep is gated. Every run leaves a receipt.
- No auto-promotion on vibes. Exact / Observed / Open labels on claims.
- Human authorization for weight and promotion changes.
- Failures are logged, not rerun away.

## Run

```bash
git clone https://github.com/jacksonjp0311-gif/PacketLM
cd PacketLM
python -m packetlm.mind
```

## Key docs

- `docs/TWOLAYER_GATE.md` — two-layer engine, scaled, independent-verified
- `docs/CROSS_FAMILY_GATE.md` — interference and disambiguation
- `docs/REAL_INGEST.md` — real prose, threshold fix
- `docs/ZERO_OVERLAP_GATE.md` — measured negative boundary
- `docs/SEED_INVARIANT.md` — deterministic acceptance
- `docs/DOMAIN_SCOPE.md` — scoped ranking at 50 facts
- `docs/SUBDOMAIN.md` — hierarchical scopes at 200 facts
- `docs/ATLAS_FED.md` — federation as knowledge source
- `docs/CLAIM_FEED.md` — structured claim ingestion
- `docs/CROSS_DOMAIN.md` — cross-domain digestion
- `docs/EVOKE.md` — search-before-build loop
- `docs/GEOTRANSFORM.md` — parked learned-router experiment
- `docs/PHI_GATE.md` — phi as measured negative

## Status

The engine answers what it was taught. The open frontier is whether feeding changes digestion — whether a Bioelectric claim makes a later Signal question answerable. That test is running.

Local-first. Evidence-gated. The center is the field.
