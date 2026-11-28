"""Phi-spaced teacher on top of TwoLayerStore.

Accepts a new fact when its overlap with the current ring sits near phi
(φ ≈ 0.618 of the ring's mean self-overlap). Writes successful compositions
back as first-class packets so later queries can build on them.
"""
from __future__ import annotations

from .twolayer import TwoLayerStore, overlap, sparse_code, hbits

PHI = 0.618
TOL = 0.15  # accept if |ratio - PHI| <= TOL


class PhiTeacher:
    def __init__(self) -> None:
        self.store = TwoLayerStore()
        self.ring: list[tuple[str, int]] = []  # label, sparse code
        self.accepted = 0
        self.rejected = 0

    def _ring_mean(self) -> float:
        if len(self.ring) < 2:
            return 0.0
        total, n = 0, 0
        for i in range(len(self.ring)):
            for j in range(i + 1, len(self.ring)):
                total += overlap(self.ring[i][1], self.ring[j][1])
                n += 1
        return total / max(n, 1)

    def offer(self, label: str, text: str) -> dict:
        sc = sparse_code(text)
        if not self.ring:
            self.store.acquire(label, text)
            self.ring.append((label, sc))
            self.accepted += 1
            return {"accepted": True, "reason": "seed", "ratio": 1.0}
        mean = self._ring_mean() or 1.0
        best = max(overlap(sc, c) for _, c in self.ring)
        ratio = best / mean if mean else 0.0
        if abs(ratio - PHI) <= TOL or ratio >= PHI:
            self.store.acquire(label, text)
            self.ring.append((label, sc))
            self.accepted += 1
            # auto-compose with strongest neighbor and write back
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
