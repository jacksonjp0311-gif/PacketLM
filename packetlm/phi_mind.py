"""Phi mind.

Teaches a phi-like spiral, runs two-layer inference, writes derived
answers back. Open ask surfaces the best composition without a planted latent.
"""
from __future__ import annotations

from .phi_teacher import PhiTeacher
from .twolayer import hbits, overlap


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
        # open path: composition must clear sparse noise by 1.25x
        open_hit = best_lab is not None and best_o >= max(4, int(sparse_top * 1.25))
        closed_hit = False
        if latent:
            closed_hit = store.infer(query, latent)
        hit = closed_hit or open_hit
        if hit and best_lab:
            label = f"derived_{self.derived}"
            text = f"{query} => {best_lab}"
            store.acquire(label, text)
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

    def second_ask_gain(self, query: str) -> dict:
        """Ask twice. Second should see the derived packet."""
        first = self.ask(query)
        second = self.ask(query)
        return {"first": first, "second": second, "grew": second["derived"] > first["derived"] or second["score"] >= first["score"]}
