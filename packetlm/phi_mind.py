"""Phi mind.

Teaches a phi-like spiral, runs two-layer inference, writes derived
answers back. Chain keeps hopping until the surface stops advancing.
"""
from __future__ import annotations

from .phi_teacher import PhiTeacher
from .twolayer import hbits, overlap, uniform_bind


def _variant(base: str, ring: int, i: int) -> str:
    parts = base.split()
    keep = parts[: max(1, int(len(parts) * 0.62))]
    return " ".join(keep + [f"r{ring}", f"i{i}", parts[-1]])


class PhiMind:
    def __init__(self) -> None:
        self.teacher = PhiTeacher()
        self.derived = 0
        self.memory: list[dict] = []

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

    def ask(self, query: str, latent: str | None = None) -> dict:
        store = self.teacher.store
        qc = hbits(query)
        best_lab, best_o = None, 0
        for lab, uc in store.uniform.items():
            o = overlap(qc, uc)
            if o > best_o:
                best_lab, best_o = lab, o
        sparse_top = 0
        if store.active:
            sparse_top = max(overlap(qc, sc) for _, sc in store.active)
        open_hit = best_lab is not None and best_o >= max(4, int(sparse_top * 1.25))
        closed_hit = store.infer(query, latent) if latent else False
        hit = closed_hit or open_hit
        if hit and best_lab:
            label = f"derived_{self.derived}"
            store.acquire(label, f"{query} => {best_lab}")
            if best_lab in store.uniform:
                store.uniform[label] = uniform_bind(store.uniform[best_lab], qc)
            self.derived += 1
            self.memory.append({"q": query, "surfaced": best_lab, "score": best_o})
        return {
            "open_hit": open_hit,
            "closed_hit": closed_hit,
            "surfaced": best_lab,
            "score": best_o,
            "sparse_top": sparse_top,
            "derived": self.derived,
        }

    def chain(self, query: str, max_hops: int = 4) -> dict:
        """Keep asking with the last surface until it stops advancing."""
        path = []
        q = query
        seen = set()
        for _ in range(max_hops):
            step = self.ask(q)
            surf = step.get("surfaced")
            path.append(surf)
            if not surf or surf in seen:
                break
            seen.add(surf)
            q = str(surf)
        return {
            "path": path,
            "length": len([p for p in path if p]),
            "unique": len(seen),
            "derived": self.derived,
        }
