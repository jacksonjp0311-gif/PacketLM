# Phi mind

`packetlm/phi_mind.py`

## Loop

1. Teach a spiral (each ring keeps ~62% of prior tokens).
2. `PhiTeacher` accepts only near-φ overlap after the peak is seeded.
3. `ask` runs two-layer inference. On hit, writes the derived answer back as a packet.

## Smoke

Seed: "Lily found a needle that can sew cloth". Rings 3 × 2. Accepted 2, rejected 5 (spiral denser than φ after peak). Both asks hit. Two derived packets written back.

## Claim boundary

Self-extending under the phi policy on the two-layer substrate. Not open-ended invention. Not a general mind. Derived packets are stored; improvement from them is unmeasured.
