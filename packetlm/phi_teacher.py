"""Teacher on TwoLayerStore.

Acceptance is a fixed overlap floor. No ratio band, no seed-sensitive zone.
Same facts always produce the same store.
"""
from __future__ import annotations

from .twolayer import TwoLayerStore, overlap, sparse_code

RELATED_MIN = 8


class PhiTeacher:
    def __init__(self) -> None:
        self.store = TwoLayerStore()
        self.ring: list[tuple[str, int]] = []
        self.texts: dict[str, str] = {}
        self.accepted = 0
        self.rejected = 0

    def offer(self, label: str, text: str) -> dict:
        sc = sparse_code(text)
        if not self.ring:
            self._accept(label, text, sc)
            return {"accepted": True, "reason": "seed"}
        best = max(overlap(sc, c) for _, c in self.ring)
        if best >= RELATED_MIN:
            self._accept(label, text, sc)
            return {"accepted": True, "reason": "related", "best": best}
        self.rejected += 1
        return {"accepted": False, "reason": "weak", "best": best}

    def _accept(self, label: str, text: str, sc: int) -> None:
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
        return {"accepted": self.accepted, "rejected": self.rejected}
