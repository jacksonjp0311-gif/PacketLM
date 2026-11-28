"""Phi mind.

answer() ranks stored texts by shared query tokens and rejects weak matches.
"""
from __future__ import annotations

from .phi_teacher import PhiTeacher
from .twolayer import hbits, overlap, uniform_bind

STOP = {"a", "an", "the", "is", "of", "for", "and", "to", "with", "what", "does"}


def _tokens(text: str) -> set[str]:
    return {t.lower().strip(".,") for t in text.split() if t.lower() not in STOP and len(t) > 2}


class PhiMind:
    def __init__(self) -> None:
        self.teacher = PhiTeacher()
        self.derived = 0

    def teach_facts(self, facts: list[tuple[str, str]]) -> dict:
        for label, text in facts:
            self.teacher.offer(label, text)
        return self.teacher.status()

    def answer(self, query: str, min_share: int = 1) -> str:
        q = _tokens(query)
        if not q:
            return ""
        ranked = []
        for lab, text in self.teacher.texts.items():
            if lab.startswith("derived_"):
                continue
            share = len(q & _tokens(text))
            if share >= min_share:
                ranked.append((share, lab, text))
        if not ranked:
            return ""
        ranked.sort(reverse=True)
        top = ranked[0]
        # include a second only if it shares as much
        parts = [top[2]]
        if len(ranked) > 1 and ranked[1][0] == top[0]:
            parts.append(ranked[1][2])
        return " | ".join(parts)
