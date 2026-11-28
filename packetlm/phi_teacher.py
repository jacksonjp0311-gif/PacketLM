"""Phi-spaced teacher on top of TwoLayerStore.

Accepts a new fact when its best overlap with the current ring, normalized
by target sparse bits, sits near phi (φ ≈ 0.618). Writes successful
compositions back as first-class packets.
"""
from __future__ import annotations

from .twolayer import TwoLayerStore, TARGET_BITS, overlap, sparse_code

PHI = 0.618
TOL = 0.12


class PhiTeacher:
    def __init__(self) -> None:
        self.store = TwoLayerStore()
        self.ring: list[tuple[str, int]] = []
        self.accepted = 0
        self.rejected = 0

    def offer(self, label: str, text: str) -> dict:
        sc = sparse_code(text)
        if not self.ring:
            self.store.acquire(label, text)
            self.ring.append((label, sc))
            self.accepted += 1
            return {"accepted": True, "reason": "seed", "ratio": 1.0}
        best = max(overlap(sc, c) for _, c in self.ring)
        ratio = best / TARGET_BITS
        if abs(ratio - PHI) <= TOL:
            self.store.acquire(label, text)
            self.ring.append((label, sc))
            self.accepted += 1
            neighbor = max(self.ring[:-1], key=lambda kv: overlap(sc, kv[1]))
            comp_label = f"{label}|{neighbor[0]}"
            self.store.compose(comp_label, label, neighbor[0])
            return {"accepted": True, "reason": "phi", "ratio": round(ratio, 3), "comp": comp_label}
        self.rejected += 1
        return {"accepted": False, "reason": "off-phi", "ratio": round(ratio, 3)}

    def status(self) -> dict:
        return {
            "ring": len(self.ring),
            "accepted": self.accepted,
            "rejected": self.rejected,
            "compositions": sum(1 for r in self.store.receipts if r.get("op") == "compose"),
        }
