"""Phi mind.

answer() ranks by query tokens. If that is empty, falls back to the
uniform composition with the strongest overlap and returns its text.
"""
from __future__ import annotations

from .phi_teacher import PhiTeacher
from .twolayer import hbits, overlap

STOP = {"a", "an", "the", "is", "of", "for", "and", "to", "with", "what", "does", "how"}


def _tokens(text: str) -> set[str]:
    return {t.lower().strip(".,") for t in text.split() if t.lower() not in STOP and len(t) > 2}


class PhiMind:
    def __init__(self) -> None:
        self.teacher = PhiTeacher()

    def teach_facts(self, facts: list[tuple[str, str]]) -> dict:
        for label, text in facts:
            self.teacher.offer(label, text)
        return self.teacher.status()

    def _lexical(self, query: str) -> str:
        q = _tokens(query)
        ranked = []
        for lab, text in self.teacher.texts.items():
            if "|" in lab or lab.startswith("derived_"):
                continue
            share = len(q & _tokens(text))
            if share:
                ranked.append((share, text))
        if not ranked:
            return ""
        ranked.sort(reverse=True)
        return ranked[0][1]

    def _composition(self, query: str) -> str:
        qc = hbits(query)
        best_lab, best_o = None, 0
        for lab, uc in self.teacher.store.uniform.items():
            o = overlap(qc, uc)
            if o > best_o:
                best_lab, best_o = lab, o
        if not best_lab or best_o < 8:
            return ""
        # prefer a base label's text if the winner is a composition
        base = best_lab.split("|")[0]
        return self.teacher.texts.get(base) or self.teacher.texts.get(best_lab, "")

    def answer(self, query: str) -> str:
        lex = self._lexical(query)
        if lex:
            return lex
        return self._composition(query)
