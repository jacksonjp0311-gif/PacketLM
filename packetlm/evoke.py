"""Evoke.

Search the federation mind first. Pin the citation. Name what is still open.
This is the search-before-build loop.
"""
from __future__ import annotations

from .atlas_fed import load_federation


def evoke(task: str) -> dict:
    mind = load_federation()
    answer = mind.answer(task)
    known = not answer.startswith("[no overlap]")
    return {
        "task": task,
        "known": known,
        "evidence": answer if known else None,
        "gap": None if known else answer,
        "next": "build within the cited scope" if known else "research the gap; keep new findings separate",
    }
