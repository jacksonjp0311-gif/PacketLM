"""ATLAS Federation as PacketLM knowledge.

Source: https://github.com/jacksonjp0311-gif/ATLAS-FEDERATION
Mission: search what is already known, keep evidence attached, build from there.
This module holds the 24 public domain entry points as teachable facts.
Full corpus ingest is a checkout; this is the federation index the mind can answer from.
"""
from __future__ import annotations

from .phi_mind import PhiMind

SOURCE = "jacksonjp0311-gif/ATLAS-FEDERATION"
PIN = "search locally, pin evidence, build within scope"

DOMAINS = [
    ("measurement", "Measurement domain: release scope and measurement methods with uncertainty"),
    ("math_physics", "Mathematics and Physics domain: edition directory of fundamental models"),
    ("signal", "Signal domain: preserved reference subset for signal methods"),
    ("cymatics", "Cymatics domain: preserved reference for resonance and pattern"),
    ("causal", "Causal reasoning domain: reference guide for causal claims"),
    ("control", "Control domain: research editions on control systems"),
    ("agent", "Agent domain: reference guide for agents"),
    ("computation", "Computation domain: reference guide for computation"),
    ("language", "Language domain: reference guide for language"),
    ("neural", "Neural Architectures domain: scoped notes on neural systems"),
    ("materials", "Materials domain: coverage matrix for materials"),
    ("chemistry", "Chemistry domain: reference guide for chemistry"),
    ("energy", "Energy domain: reference guide for energy systems"),
    ("bioelectric", "Bioelectric domain: notes on bioelectricity"),
    ("manufacturing", "Manufacturing domain: notes on fabrication"),
    ("electronics", "Electronics and Semiconductors domain: scoped hardware notes"),
    ("architecture", "Computer Architecture domain: edition directory for digital hardware"),
    ("patterns", "Software Design Patterns domain: pattern notes"),
    ("distributed", "Distributed Systems domain: scoped notes on distribution"),
    ("crypto", "Cryptographic Protocols domain: scoped protocol notes"),
    ("os", "OS Internals domain: scoped operating system notes"),
    ("network", "Network Stacks domain: scoped network notes"),
    ("database", "Database Optimization domain: scoped database notes"),
    ("compiler", "Compiler Design domain: active edition, control flow and register allocation"),
]


def load_federation() -> PhiMind:
    mind = PhiMind()
    mind.teach_facts(DOMAINS)
    return mind


def ask_federation(query: str) -> str:
    return load_federation().answer(query)
