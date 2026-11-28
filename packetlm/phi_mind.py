"""Phi mind.

Chain can prefer unseen surfaces. chain_peak stops when overlap with the
original query stops improving.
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

    def _best(self, query: str, avoid: set[str] | None = None) -> tuple[str | None, int, int]:
        store = self.teacher.store
        qc = hbits(query)
        avoid = avoid or set()
        best_lab, best_o = None, 0
        for lab, uc in store.uniform.items():
            if lab in avoid:
                continue
            o = overlap(qc, uc)
            if o > best_o:
                best_lab, best_o = lab, o
        sparse_top = max((overlap(qc, sc) for _, sc in store.active), default=0)
        return best_lab, best_o, sparse_top

    def ask(self, query: str, latent: str | None = None, avoid: set[str] | None = None) -> dict:
        store = self.teacher.store
        best_lab, best_o, sparse_top = self._best(query, avoid)
        open_hit = best_lab is not None and best_o >= max(4, int(sparse_top * 1.25))
        if open_hit and best_lab:
            label = f"derived_{self.derived}"
            store.acquire(label, f"{query} => {best_lab}")
            if best_lab in store.uniform:
                store.uniform[label] = uniform_bind(store.uniform[best_lab], hbits(query))
            self.derived += 1
            self.memory.append({"q": query, "surfaced": best_lab, "score": best_o})
        return {"surfaced": best_lab, "score": best_o, "derived": self.derived}

    def chain(self, query: str, max_hops: int = 6, prefer_unseen: bool = True) -> dict:
        path, q, seen = [], query, set()
        for _ in range(max_hops):
            step = self.ask(q, avoid=seen if prefer_unseen else None)
            surf = step.get("surfaced")
            path.append(surf)
            if not surf or surf in seen:
                break
            seen.add(surf)
            q = str(surf)
        return {"path": path, "unique": len(seen)}

    def chain_peak(self, query: str, max_hops: int = 6) -> dict:
        """Stop when a new surface no longer improves overlap with the original query."""
        qc = hbits(query)
        path, q, seen = [], query, set()
        best = 0
        for _ in range(max_hops):
            step = self.ask(q, avoid=seen)
            surf = step.get("surfaced")
            if not surf:
                break
            score = overlap(hbits(str(surf)), qc)
            path.append({"surface": surf, "complete": score})
            if score < best:
                break
            best = score
            if surf in seen:
                break
            seen.add(surf)
            q = str(surf)
        return {"path": path, "best": best, "steps": len(path)}
