# Phi teacher — integrated

`packetlm/phi_teacher.py`

## Behavior

- First fact seeds the ring.
- Later facts are accepted when overlap with the current ring is near φ (0.618) or above, within tolerance 0.15.
- On accept, the fact is acquired into the two-layer store and composed with its strongest neighbor. The composition is written back as a packet.
- Off-phi facts are rejected and counted.

## Status

Wired. Not yet a registered amortization or inference gate. Growth policy only.

## Next

Feed a spiral of real or synthetic facts and measure whether cross-ring inference improves versus ungated ingest.
