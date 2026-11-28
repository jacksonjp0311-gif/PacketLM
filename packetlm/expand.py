"""Small expansion map.

Maps paraphrase tokens onto terms that appear in stored facts.
Explicit. Not learned. Used only when lexical rank is empty.
"""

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


def expand_query(query: str) -> str:
    extra = []
    for tok in query.lower().split():
        extra.extend(EXPAND.get(tok.strip(".,?"), []))
    if not extra:
        return query
    return query + " " + " ".join(extra)
