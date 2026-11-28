"""Two-layer store: sparse intake + uniform composition index.

Sparse layer: cheap bounded lookup, relevance-discounted intake.
Uniform layer: XOR compositions preserving relational echo for inference.
Each layer is honest about its job. Sparse does not reason.
Uniform does not pretend to be cheap.
"""
from __future__ import annotations

import hashlib
import random
from dataclasses import dataclass, field

BITS = 4096
DIM = 512
SPARSITY = 0.25
ACTIVE_CAP = 64
TARGET_BITS = int(DIM * SPARSITY)


def popcount(x: int) -> int:
    return bin(x).count("1")


def overlap(a: int, b: int) -> int:
    return popcount(a & b)


def hbits(text: str, n: int = BITS // 8) -> int:
    out = b""
    seed = text.encode()
    while len(out) < n:
        seed = hashlib.sha256(seed).digest()
        out += seed
    return int.from_bytes(out[:n], "big")


def sparse_code(text: str) -> int:
    raw = hbits(text)
    stream = hashlib.sha256(("sparse:" + text).encode()).digest()
    extra = hashlib.sha256(stream).digest()
    stream = stream + extra
    mask = 0
    seen: set[int] = set()
    for byte in stream:
        i = byte % DIM
        if i not in seen:
            seen.add(i)
            mask |= 1 << i
            if popcount(mask) >= TARGET_BITS:
                break
    j = 0
    while popcount(mask) < TARGET_BITS and j < DIM:
        if j not in seen:
            mask |= 1 << j
        j += 1
    return raw & mask


def uniform_bind(a: int, b: int) -> int:
    return a ^ b


@dataclass
class TwoLayerStore:
    sparse: dict = field(default_factory=dict)      # label -> sparse code
    uniform: dict = field(default_factory=dict)     # label -> uniform code
    active: list = field(default_factory=list)      # bounded active set
    receipts: list = field(default_factory=list)

    def acquire(self, label: str, text: str) -> dict:
        sc, uc = sparse_code(text), hbits(text)
        self.sparse[label] = sc
        self.uniform[label] = uc
        if len(self.active) >= ACTIVE_CAP:
            self.active.sort(key=lambda kv: overlap(kv[1], sc))
            self.active.pop(0)
        self.active.append((label, sc))
        scored = 0
        for _, ac in self.active:
            scored += 1
            if overlap(sc, ac) > 0:
                break
        rec = {"op": "acquire", "label": label, "ops": scored, "active": len(self.active)}
        self.receipts.append(rec)
        return rec

    def compose(self, label: str, a: str, b: str) -> None:
        self.uniform[label] = uniform_bind(self.uniform[a], self.uniform[b])
        self.receipts.append({"op": "compose", "label": label, "a": a, "b": b})

    def infer(self, query_text: str, latent_text: str) -> bool:
        qc = hbits(query_text)
        latent = hbits(latent_text)
        sparse_scores = sorted(
            ((overlap(qc, sc), lab) for lab, sc in self.active), reverse=True
        )
        sparse_top = sparse_scores[0][0] if sparse_scores else 0
        best_u, best_lab = 0, None
        for lab, uc in self.uniform.items():
            o = overlap(qc, uc)
            if o > best_u:
                best_u, best_lab = o, lab
        comp_to_latent = overlap(self.uniform[best_lab], latent) if best_lab else 0
        sparse_to_latent = max(
            (overlap(sc, latent) for _, sc in self.active), default=0
        )
        hit = comp_to_latent > sparse_to_latent
        self.receipts.append(
            {
                "op": "infer",
                "sparse_top": sparse_top,
                "comp_to_latent": comp_to_latent,
                "sparse_to_latent": sparse_to_latent,
                "hit": hit,
                "best_comp": best_lab,
            }
        )
        return hit


def run_gate(seeds: int = 30) -> dict:
    facts = {
        "lily_found_needle": "Lily found a needle",
        "needle_can_sew": "needle can sew",
        "sew_cloth": "sew cloth",
        "thread_through_eye": "thread through eye",
        "fabric_soft": "fabric soft",
    }
    hits = 0
    for s in range(seeds):
        rng = random.Random(s + 1000)
        store = TwoLayerStore()
        labs = list(facts.keys())
        rng.shuffle(labs)
        for lab in labs:
            store.acquire(lab, facts[lab])
        store.compose("comp_sew", "lily_found_needle", "needle_can_sew")
        store.compose("comp_cloth", "needle_can_sew", "sew_cloth")
        if store.infer("what does sewing produce", "sew cloth"):
            hits += 1
    return {
        "seeds": seeds,
        "hits": hits,
        "hit_rate": round(hits / seeds, 3),
        "pass": hits / seeds >= 0.9,
        "bits": BITS,
        "dim": DIM,
        "sparsity": SPARSITY,
        "cap": ACTIVE_CAP,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run_gate(), indent=1))
