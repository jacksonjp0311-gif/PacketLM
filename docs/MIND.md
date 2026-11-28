# Mind loop

`packetlm/mind.py`

## What it does

- Teaches a spiral: each ring keeps ~62% of the previous ring's tokens (phi-like share).
- Offers every fact to `PhiTeacher` (accept near-φ, write composition back).
- `ask(query, latent)` runs two-layer inference. On a hit, writes the derived answer back as a packet.

## Goal alignment

This is the self-extending loop: the store grows by what the engine produced, under the phi growth policy, on the two-layer substrate.

## Not yet

- No registered gate on cross-ring hit rate under this live policy.
- Derived packets are stored; whether they improve later inference is unmeasured.
