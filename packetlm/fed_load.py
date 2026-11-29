"""Load ATLAS Federation claims from a local checkout.

If ATLAS_FED or ./ATLAS-FEDERATION exists, read data_claims*.jsonl.
Otherwise return empty. Never pretend the corpus is loaded.
"""
from __future__ import annotations

import json
import os
from pathlib import Path


def _roots() -> list[Path]:
    env = os.environ.get("ATLAS_FED")
    cands = []
    if env:
        cands.append(Path(env))
    cands.append(Path("ATLAS-FEDERATION"))
    cands.append(Path.home() / "ATLAS-FEDERATION")
    return [p for p in cands if p.is_dir()]


def load_claims(limit: int = 200) -> list[tuple[str, str]]:
    facts: list[tuple[str, str]] = []
    for root in _roots():
        for path in root.rglob("data_claims*.jsonl"):
            for i, line in enumerate(path.read_text(errors="ignore").splitlines()):
                if not line.strip():
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                content = rec.get("content") or {}
                text = content.get("text") or ""
                lim = ""
                lims = content.get("limitations") or []
                if lims:
                    lim = " Limit: " + lims[0]
                cite = f"{path.relative_to(root)}: {text}{lim}"
                facts.append((f"{path.parent.name}_{i}", cite[:500]))
                if len(facts) >= limit:
                    return facts
        if facts:
            return facts
    return facts
