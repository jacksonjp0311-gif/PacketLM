"""Phi-spaced teacher on top of TwoLayerStore.

Second fact with meaningful overlap seeds the peak. Later facts are
accepted when best overlap sits near phi of that peak. Compositions are
written back.
"""
from __future__ import annotations

from .twolayer import TwoLayerStore, overlap, sparse_code

PHI = 0.618
TOL = 0.18
MIN_BITS = 4


class PhiTeacher:
    def __init__(self) -> None:
        self.store = TwoLayerStore()
        self.ring: list[tuple[str, int]] = []
        self.accepted = 0
        self.rejected = 0
        self.peak = 0

    def offer(self, label: str, text: str) -> dict:
        sc = sparse_code(text)
        if not self.ring:
            self.store.acquire(label, text)
            self.ring.append((label, sc))
            self.accepted += 1
            return {"accepted": True, "reason": "seed", "ratio": 1.0}
        best = max(overlap(sc, c) for _, c in self.ring)
        if self.peak == 0:
            if best >= MIN_BITS:
                self._accept(label, text, sc, best)
                self.peak = best
                return {"accepted": True, "reason": "peak-seed", "ratio": 1.0, "best": best}
            self.rejected += 1
            return {"accepted": False, "reason": "too-weak", "best": best}
        ratio = best / self.peak
        if abs(ratio - PHI) <= TOL and best >= MIN_BITS:
            self._accept(label, text, sc, best)
            self.peak = max(self.peak, best)
            return {"accepted": True, "reason": "phi", "ratio": round(ratio, 3)}
        self.rejected += 1
        return {"accepted": False, "reason": "off-phi", "ratio": round(ratio, 3), "best": best}

    def _accept(self, label: str, text: str, sc: int, best: int) -> None:
        self.store.acquire(label, text)
        self.ring.append((label, sc))
        self.accepted += 1
        if len(self.ring) >= 2:
            neighbor = max(self.ring[:-1], key=lambda kv: overlap(sc, kv[1]))
            self.store.compose(f"{label}|{neighbor[0]}", label, neighbor[0])

    def status(self) -> dict:
        return {
            "ring": len(self.ring),
            "accepted": self.accepted,
            "rejected": self.rejected,
            "peak": self.peak,
            "compositions": sum(1 for r in self.store.receipts if r.get("op") == "compose"),
        }
