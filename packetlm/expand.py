"""Expansion map.

Static map plus a grow() that aliases each fact label to its distinctive tokens.
Used only when lexical rank is empty.
"""
from __future__ import annotations

EXPAND = {
    "heat": ["thermal", "homeostasis"],
    "hot": ["thermal"],
    "stable": ["homeostasis", "control"],
    "stability": ["homeostasis"],
    "machine": ["cpu", "computational"],
    "intelligence": ["agi"],
    "general": ["agi"],
    "far": ["distance", "remaining"],
    "theory": ["rctt", "resonance"],
    "evidence": ["locus", "receipt"],
    "memory": ["cortex"],
    "routing": ["thalamus", "cortex"],
}

STOP = {"a", "an", "the", "is", "of", "for", "and", "to", "with", "local", "first"}


def grow(facts: list[tuple[str, str]]) -> dict[str, list[str]]:
    """Alias rare tokens in each fact back to that fact's distinctive words."""
    grown = {k: list(v) for k, v in EXPAND.items()}
    for label, text in facts:
        toks = [t.lower().strip(".,") for t in text.split() if t.lower() not in STOP and len(t) > 3]
        # label itself expands to its own text tokens
        grown.setdefault(label.lower(), [])
        for t in toks[:4]:
            if t not in grown[label.lower()]:
                grown[label.lower()].append(t)
        # each distinctive token expands to the label
        for t in toks[:3]:
            grown.setdefault(t, [])
            if label.lower() not in grown[t]:
                grown[t].append(label.lower())
    return grown


def expand_query(query: str, extra: dict | None = None) -> str:
    table = extra or EXPAND
    out = []
    for tok in query.lower().split():
        out.extend(table.get(tok.strip(".,?"), []))
    if not out:
        return query
    return query + " " + " ".join(out)
