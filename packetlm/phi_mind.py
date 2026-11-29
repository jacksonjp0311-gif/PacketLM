"""Phi mind.

Lexical and aliases decide whether anything is known.
Uniform layer only re-ranks among texts that already share a token.
Zero lexical overlap is always [no overlap]. Geometry does not invent a hit.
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

    def _candidates(self, query: str) -> list[tuple[int, str, str]]:
        q = _tokens(query)
        ranked = []
        for lab, text in self.teacher.texts.items():
            if "|" in lab:
                continue
            share = len(q & _tokens(text))
            if share:
                ranked.append((share, lab, text))
        return ranked

    def _rerank(self, query: str, cands: list[tuple[int, str, str]]) -> str:
        if not cands:
            return ""
        qc = hbits(query)
        scored = []
        for share, lab, text in cands:
            uc = self.teacher.store.uniform.get(lab)
            geo = overlap(qc, uc) if uc is not None else 0
            scored.append((share, geo, text))
        scored.sort(reverse=True)
        return scored[0][2]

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
        cands = self._candidates(query)
        if not cands:
            expanded = expand_query(query, self._grown)
            if expanded != query:
                cands = self._candidates(expanded)
        if not cands:
            return self._nearest(query)
        return self._rerank(query, cands)
