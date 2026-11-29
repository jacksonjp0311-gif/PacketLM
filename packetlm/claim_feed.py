"""Claim feeder.

Checkout of ATLAS Federation wins. Literals are the fallback.
Does not claim the corpus is loaded when the checkout is absent.
"""
from __future__ import annotations

from .atlas_fed import load_federation
from .fed_load import load_claims
from .twolayer import sparse_code

CLAIMS = [
    ("be_01", "Bioelectric/data_claims_v0.1.0.jsonl: Dimensional consistency for bioelectric systems. Bounded mathematical model. No membrane geometry or patient outcome is measured."),
    ("be_02", "Bioelectric/data_claims_v0.1.0.jsonl: Ion activities, chemical potential and membrane separation. Do not infer equilibrium from one voltage measurement."),
    ("be_03", "Bioelectric/data_claims_v0.1.0.jsonl: Nernst equilibrium voltage with explicit valence and units. Not a personal health measurement."),
    ("be_04", "Bioelectric/data_claims_v0.1.0.jsonl: Goldman-Hodgkin-Katz constant-field voltage. A fitted GHK voltage does not identify unique permeability values."),
    ("be_05", "Bioelectric/data_claims_v0.1.0.jsonl: Passive membrane as capacitor and conductance network. Lumped RC response, not a measured squid axon."),
    ("be_06", "Bioelectric/data_claims_v0.1.0.jsonl: Parallel channel conductances and current conservation. Do not infer tissue health from this example."),
]


def load_fed() -> object:
    mind = load_federation()
    pulled = load_claims()
    source = "checkout" if pulled else "literals"
    rows = pulled or CLAIMS
    for label, text in rows:
        mind.teacher._accept(label, text, sparse_code(text))
    mind.source = source  # type: ignore[attr-defined]
    mind.fed_count = len(rows)  # type: ignore[attr-defined]
    return mind
