"""Claim feeder.

Teaches federation claim text plus its limitation so the mind keeps the boundary.
Source: ATLAS-FEDERATION Bioelectric/data_claims_v0.1.0.jsonl
"""
from __future__ import annotations

from .atlas_fed import load_federation
from .twolayer import sparse_code

# First claims, text + limitation, path as citation.
CLAIMS = [
    ("be_01", "Bioelectric/data_claims_v0.1.0.jsonl: Dimensional consistency for bioelectric systems. Bounded mathematical model. No membrane geometry or patient outcome is measured. Software evidence is not a biomedical measurement."),
    ("be_02", "Bioelectric/data_claims_v0.1.0.jsonl: Ion activities, chemical potential and membrane separation. Do not infer equilibrium from one voltage measurement."),
    ("be_03", "Bioelectric/data_claims_v0.1.0.jsonl: Nernst equilibrium voltage with explicit valence and units. Not a personal health measurement. No clinical thresholds are inferred."),
    ("be_04", "Bioelectric/data_claims_v0.1.0.jsonl: Goldman-Hodgkin-Katz constant-field voltage. A fitted GHK voltage does not identify unique permeability values or validate clinical inference."),
    ("be_05", "Bioelectric/data_claims_v0.1.0.jsonl: Passive membrane as capacitor and conductance network. Lumped RC response, not a measured squid axon or a stimulation dose."),
    ("be_06", "Bioelectric/data_claims_v0.1.0.jsonl: Parallel channel conductances and current conservation. Do not infer tissue health or action-potential threshold from this example."),
]


def load_fed() -> object:
    mind = load_federation()
    for label, text in CLAIMS:
        mind.teacher._accept(label, text, sparse_code(text))
    return mind
