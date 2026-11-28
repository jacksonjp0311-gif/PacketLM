"""Phi mind.

answer() ranks by query tokens. If empty, expands the query through a
small explicit map and ranks again. Composition fallback only on a clear win.
"""
from __future__ import annotations

from .phi_teacher import PhiTeacher
from .twolayer import hbits, overlap
from .expand import expand_query

STOP = {"a", "an", "the", "is", "of", "for", "and", "to", "with", "what", "does", "how", "keeps", "under"}


def _tokens(text: str) -> set[str]:
    return {t.lower().strip(".,?") for t in text.split() if t.lower() not in STOP and len(t) > 2}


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
            if "|" in lab:
                continue
            share = len(q & _tokens(text))
            if share:
                ranked.append((share, text))
        if not ranked:
            return ""
        ranked.sort(reverse=True)
        return ranked[0][1]

    def answer(self, query: str) -> str:
        lex = self._lexical(query)
        if lex:
            return lex
        expanded = expand_query(query)
        if expanded != query:
            lex = self._lexical(expanded)
            if lex:
                return lex
        return ""
