# PacketLM

PacketLM is a governed retrieval-composition engine. Knowledge lives in sparse binary codes. A uniform layer binds pairs into compositions. A query activates what matches; the rest stays closed.

It is not a transformer. It is not a general mind. It answers from what it was taught, refuses what it wasn't, and does both the same way every time.

## What it does

- **Stores** facts as sparse codes with a seed-invariant overlap floor.
- **Binds** pairs into uniform compositions.
- **Answers** by shared words, then aliases grown from taught facts.
- **Refuses** honestly — `[no overlap]` plus the nearest fact.
- **Cites** — federation answers carry the source path.
- **Evokes** — search the federation first, pin evidence, then build.

## Federation as food

ATLAS Federation is what the mind is fed, not what the mind is.

Live on main:

- 24 domain entry points
- 7 source-linked guide leads
- 6 Bioelectric claims with limitations attached (`packetlm/claim_feed.py`)

A query about Nernst returns the claim and its boundary (not a health measurement). A wording about charge separation across a boundary hit the membrane claim. Unrelated still refuses.

Full ~640-claim corpus is in the federation repo. The running feeder is the first slice. Digestion across domains is partial: shared physical structure can transfer; shared vocabulary alone does not.

## Measured

- Federation index gate: 11/11
- Deterministic accept: 20 runs, 1 answer tuple
- Phi as a growth law: failed independence under a pinned hash
- Two-layer split and bounded retrieval: survived

## Governance

Every keep is gated. Failures stay logged. No auto-promotion.

## Run

```bash
git clone https://github.com/jacksonjp0311-gif/PacketLM
cd PacketLM
python -c "from packetlm.evoke import evoke; print(evoke('Nernst voltage'))"
```

## Docs

- `docs/ATLAS_FED.md` — federation as source
- `docs/CLAIM_FEED.md` — claim feed with boundaries
- `docs/FED_GATE.md` — 11/11 question gate
- `docs/EVOKE.md` — search-before-build
- `docs/DETERMINISTIC.md` — seed-invariant accept
- `docs/PHI_GATE.md` — phi as measured negative

Local-first. Evidence-gated. The center is the field.
