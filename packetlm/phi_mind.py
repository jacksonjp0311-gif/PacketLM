"""Phi mind.

answer() ranks by tokens, then grown aliases, then the uniform layer.
Uniform returns only on a clear margin over the runner-up. Else no overlap.
"""
from __future__ import annotations

from .phi_teacher import PhiTeacher
from .expand import expand_query, grow
from .twolayer import hbits, overlap

STOP = {"a", "an", "the", "is", "of", "for", "and", "to", "with", "what", "does", "how", "keeps", "under"}


def _tokens(text: str) -> set[str]:
    return {t.lower().strip(".,?") for t in text.split() if t.lower() not in STOP and len(t) > 2}


class PhiMind:
    def __init__(self) -> None:
        self.teacher = PhiTeacher()
        self._grown: dict = {}

    def teach_facts(self, facts: list[tuple[str, str]]) -> dict:
        self._grown = grow(facts)
        for label, text in facts:
            self.teacher.offer(label, text)
        return self.teacher.status()

    def _lexical(self, query: str) -> str:
        q = _tokens(query)
        ranked = []
        for lab, text in self.teacher.texts.items():
            if "|" in lab:
                continue
            share = len(q & _tokens(text))
            if share:
                ranked.append((share, text))
        if not ranked:
            return ""
        ranked.sort(reverse=True)
        return ranked[0][1]

    def _uniform(self, query: str) -> str:
        store = self.teacher.store
        qc = hbits(query)
        scored = sorted(
            ((overlap(qc, uc), lab) for lab, uc in store.uniform.items() if "|" not in lab),
            reverse=True,
        )
        if len(scored) < 2:
            return ""
        best_o, best_lab = scored[0]
        second_o = scored[1][0]
        sparse_top = max((overlap(qc, sc) for _, sc in store.active), default=0)
        if best_o < max(12, int(sparse_top * 1.2)):
            return ""
        if best_o < second_o * 1.15:
            return ""
        return self.teacher.texts.get(best_lab, "")

    def _nearest(self, query: str) -> str:
        qc = hbits(query)
        best_lab, best_o = None, -1
        for lab, uc in self.teacher.store.uniform.items():
            if "|" in lab:
                continue
            o = overlap(qc, uc)
            if o > best_o:
                best_lab, best_o = lab, o
        text = self.teacher.texts.get(best_lab, "") if best_lab else ""
        return f"[no overlap] nearest: {text}" if text else "[no overlap]"

    def answer(self, query: str) -> str:
        lex = self._lexical(query)
        if lex:
            return lex
        expanded = expand_query(query, self._grown)
        if expanded != query:
            lex = self._lexical(expanded)
            if lex:
                return lex
        uni = self._uniform(query)
        if uni:
            return uni
        return self._nearest(query)
