"""Phi mind.

Can teach a list of real facts. answer() joins the texts of the peak path.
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

    def teach_facts(self, facts: list[tuple[str, str]]) -> dict:
        """Offer labeled real facts. Phi gate still applies after the seed."""
        for i, (label, text) in enumerate(facts):
            self.teacher.offer(label, text)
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

    def ask(self, query: str, avoid: set[str] | None = None) -> dict:
        store = self.teacher.store
        best_lab, best_o, _ = self._best(query, avoid)
        open_hit = best_lab is not None and best_o >= 4
        if open_hit and best_lab:
            label = f"derived_{self.derived}"
            store.acquire(label, f"{query} => {best_lab}")
            self.teacher.texts[label] = self.teacher.texts.get(best_lab, best_lab)
            if best_lab in store.uniform:
                store.uniform[label] = uniform_bind(store.uniform[best_lab], hbits(query))
            self.derived += 1
        return {"surfaced": best_lab, "score": best_o}

    def chain_peak(self, query: str, max_hops: int = 4) -> dict:
        qc = hbits(query)
        path, q, seen = [], query, set()
        best_score, best_lab = 0, None
        texts = []
        for _ in range(max_hops):
            step = self.ask(q, avoid=seen)
            surf = step.get("surfaced")
            if not surf:
                break
            score = overlap(hbits(str(surf)), qc)
            path.append(surf)
            t = self.teacher.texts.get(surf)
            if t and t not in texts:
                texts.append(t)
            if score >= best_score:
                best_score, best_lab = score, surf
            else:
                break
            if surf in seen:
                break
            seen.add(surf)
            q = str(surf)
        return {"path": path, "best": best_lab, "texts": texts, "score": best_score}

    def answer(self, query: str) -> str:
        peak = self.chain_peak(query)
        return " | ".join(peak.get("texts") or [])
