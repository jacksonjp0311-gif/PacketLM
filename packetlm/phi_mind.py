"""Phi mind.

Teaches a phi-like spiral into PhiTeacher, runs two-layer inference,
and writes derived answers back so the store grows by what it produced.
"""
from __future__ import annotations

from .phi_teacher import PhiTeacher


def _variant(base: str, ring: int, i: int) -> str:
    parts = base.split()
    keep = parts[: max(1, int(len(parts) * 0.62))]
    return " ".join(keep + [f"r{ring}", f"i{i}", parts[-1]])


class PhiMind:
    def __init__(self) -> None:
        self.teacher = PhiTeacher()
        self.derived = 0

    def teach(self, seed_text: str, rings: int = 4, per_ring: int = 3) -> dict:
        self.teacher.offer("seed", seed_text)
        prev = [seed_text]
        for r in range(1, rings + 1):
            nxt = []
            for i in range(per_ring):
                text = _variant(prev[i % len(prev)], r, i)
                res = self.teacher.offer(f"r{r}_{i}", text)
                if res.get("accepted"):
                    nxt.append(text)
            prev = nxt or prev
        return self.teacher.status()

    def ask(self, query: str, latent: str) -> dict:
        hit = self.teacher.store.infer(query, latent)
        if hit:
            self.teacher.store.acquire(f"derived_{self.derived}", f"{query} => {latent}")
            self.derived += 1
        return {"hit": hit, "derived": self.derived, "status": self.teacher.status()}
