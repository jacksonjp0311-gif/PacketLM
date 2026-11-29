"""ATLAS Federation as PacketLM knowledge.

Index facts go through the overlap floor. Guide leads are source-linked
and always accepted so citations land even when sparse overlap is low.
"""
from __future__ import annotations

from .phi_mind import PhiMind
from .twolayer import sparse_code

SOURCE = "jacksonjp0311-gif/ATLAS-FEDERATION"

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

DEEP = [
    ("causal_guide", "Causal/Causal_Reference_Guide_v1.0.0.md: Begin with the scientific question and target estimand."),
    ("agent_guide", "Agent/Agent_Reference_Guide_v1.0.0.md: Read a chapter, reproduce its model, review its counterexample, then check source scope."),
    ("energy_guide", "Energy/Energy_Atlas_Reference_v1.0.0.md: Derives formulas with units and limits. A correct energy calculation cannot verify a real battery."),
    ("language_guide", "Language/Language_Reference_Guide_v1.0.0.md: Scoped reference to language science, not a universal grammar or working translator."),
    ("compiler_guide", "Compiler_Design/README_v0.2.0.md: First substantive release edition of Compiler Design, not scoped v1 acceptance."),
    ("computation_guide", "Computation/Computation_Reference_Guide_v1.0.0.md: Scoped offline scientific reference, not a certified formal verifier."),
    ("chemistry_guide", "Chemistry/Chemistry_Reference_Guide_v1.0.0.md: Research text, not a semiconductor processing manual or chemical safety approval."),
]


def load_federation() -> PhiMind:
    mind = PhiMind()
    mind.teach_facts(DOMAINS)
    # source-linked guides always enter
    for label, text in DEEP:
        mind.teacher._accept(label, text, sparse_code(text))
    return mind


def ask_federation(query: str) -> str:
    return load_federation().answer(query)
