"""ATLAS Federation as PacketLM knowledge.

Source: https://github.com/jacksonjp0311-gif/ATLAS-FEDERATION
Index facts plus guide leads with source paths. Claims stay source-linked.
"""
from __future__ import annotations

from .phi_mind import PhiMind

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

# Lead text from checked-out guides. Path is the citation.
DEEP = [
    ("causal_guide", "Causal/Causal_Reference_Guide_v1.0.0.md: Begin with the scientific question and target estimand. Chapter directory includes bounds and identification."),
    ("agent_guide", "Agent/Agent_Reference_Guide_v1.0.0.md: Read a chapter, reproduce its model, review its counterexample, then check source scope. Original scientific editions."),
    ("energy_guide", "Energy/Energy_Atlas_Reference_v1.0.0.md: The chapter derives formulas with units and their limits. A correct energy calculation cannot verify a real battery."),
    ("language_guide", "Language/Language_Reference_Guide_v1.0.0.md: Scoped human-readable reference to language science, not a universal grammar or working translator."),
    ("compiler_guide", "Compiler_Design/README_v0.2.0.md: First substantive release edition of Compiler Design, not scoped v1 acceptance. Extends the exact 23-node checkpoint."),
    ("cymatics_guide", "Cymatics/README.md: Supplementary publication guide. Reference files retain their original identities."),
    ("computation_guide", "Computation/Computation_Reference_Guide_v1.0.0.md: Scoped offline scientific reference, not a certified general-purpose formal verifier or a live AI system."),
    ("chemistry_guide", "Chemistry/Chemistry_Reference_Guide_v1.0.0.md: Research text and finite computational reference, not a semiconductor processing manual or chemical safety approval."),
]


def load_federation(deep: bool = True) -> PhiMind:
    mind = PhiMind()
    mind.teach_facts(DOMAINS + (DEEP if deep else []))
    return mind


def ask_federation(query: str) -> str:
    return load_federation().answer(query)
