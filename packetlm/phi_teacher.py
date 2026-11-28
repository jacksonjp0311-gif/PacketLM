"""Phi-spaced teacher on top of TwoLayerStore.

Phi accepts are marked. Facts with real overlap but off-phi are accepted
as related so diverse knowledge can enter. Weak facts are still rejected.
"""
from __future__ import annotations

from .twolayer import TwoLayerStore, overlap, sparse_code

PHI = 0.618
TOL = 0.18
MIN_BITS = 4
RELATED_MIN = 8


class PhiTeacher:
    def __init__(self) -> None:
        self.store = TwoLayerStore()
        self.ring: list[tuple[str, int]] = []
        self.texts: dict[str, str] = {}
        self.accepted = 0
        self.rejected = 0
        self.phi_count = 0
        self.related_count = 0
        self.peak = 0

    def offer(self, label: str, text: str) -> dict:
        sc = sparse_code(text)
        if not self.ring:
            self._accept(label, text, sc, "seed")
            return {"accepted": True, "reason": "seed"}
        best = max(overlap(sc, c) for _, c in self.ring)
        if self.peak == 0 and best >= MIN_BITS:
            self._accept(label, text, sc, "peak-seed")
            self.peak = best
            return {"accepted": True, "reason": "peak-seed", "best": best}
        ratio = best / self.peak if self.peak else 0.0
        if abs(ratio - PHI) <= TOL and best >= MIN_BITS:
            self._accept(label, text, sc, "phi")
            self.peak = max(self.peak, best)
            self.phi_count += 1
            return {"accepted": True, "reason": "phi", "ratio": round(ratio, 3)}
        if best >= RELATED_MIN:
            self._accept(label, text, sc, "related")
            self.related_count += 1
            return {"accepted": True, "reason": "related", "best": best}
        self.rejected += 1
        return {"accepted": False, "reason": "weak", "best": best}

    def _accept(self, label: str, text: str, sc: int, reason: str) -> None:
        self.store.acquire(label, text)
        self.texts[label] = text
        self.ring.append((label, sc))
        self.accepted += 1
        if len(self.ring) >= 2:
            neighbor = max(self.ring[:-1], key=lambda kv: overlap(sc, kv[1]))
            comp = f"{label}|{neighbor[0]}"
            self.store.compose(comp, label, neighbor[0])
            self.texts[comp] = f"{text} + {self.texts.get(neighbor[0], neighbor[0])}"

    def status(self) -> dict:
        return {
            "accepted": self.accepted,
            "rejected": self.rejected,
            "phi": self.phi_count,
            "related": self.related_count,
            "compositions": sum(1 for r in self.store.receipts if r.get("op") == "compose"),
        }
