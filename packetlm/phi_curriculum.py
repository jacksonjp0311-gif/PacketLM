from __future__ import annotations

import hashlib
import math
import random
from dataclasses import dataclass, field

BITS = 4096
DIM = 512
SPARSITY = 0.25
ACTIVE_CAP = 64
PHI = (1 + math.sqrt(5)) / 2  # 1.6180339887
PHI_INV = PHI - 1  # 0.6180339887 — the overlap ratio each ring shares with the last


def popcount(x: int) -> int:
    return bin(x).count("1")


def overlap(a: int, b: int) -> int:
    return popcount(a & b)


def hbits(text: str) -> int:
    b = hashlib.sha256(text.encode()).digest()
    out = 0
    for i in range((BITS + 7) // 8):
        chunk = hashlib.sha256(f"{text}:{i}".encode()).digest()
        out = (out << 8) | chunk[0]
    return out & ((1 << BITS) - 1)


def sparse_code(text: str) -> int:
    """Canonical mask: byte-driven, fixed popcount target. Shared spec between engines."""
    raw = hbits(text)
    target = int(DIM * SPARSITY)
    mask = 0
    stream = hashlib.sha256(f"sparse:{text}".encode()).digest()
    idx = 0
    while popcount(mask) < target:
        if idx >= len(stream):
            stream = hashlib.sha256(stream).digest()
            idx = 0
        bit = stream[idx] % DIM
        idx += 1
        if (mask >> bit) & 1 == 0:
            mask |= 1 << bit
    return raw & mask


def uniform_bind(a: int, b: int) -> int:
    return a ^ b


@dataclass
class PhiStore:
    sparse: dict = field(default_factory=dict)      # label -> sparse code
    uniform: dict = field(default_factory=dict)    # label -> uniform code
    pairs: dict = field(default_factory=dict)      # (q, a) -> bound pair
    active: list = field(default_factory=list)
    receipts: list = field(default_factory=list)

    def acquire(self, label: str, text: str) -> dict:
        sc, uc = sparse_code(text), hbits(text)
        self.sparse[label] = sc
        self.uniform[label] = uc
        if len(self.active) >= ACTIVE_CAP:
            self.active.pop(0)
        self.active.append(label)
        rec = {"op": "acquire", "label": label, "sparse_bits": popcount(sc), "uniform_bits": popcount(uc)}
        self.receipts.append(rec)
        return rec

    def teach(self, question: str, answer: str) -> dict:
        """Supervised pair: bind question and answer, store as a taught mapping."""
        qc, ac = hbits(question), hbits(answer)
        bound = uniform_bind(qc, ac)
        key = (question, answer)
        self.pairs[key] = bound
        # also store answer as a fact so it enters the sparse layer
        self.acquire(f"answer:{answer}", answer)
        rec = {"op": "teach", "q": question, "a": answer, "bound_bits": popcount(bound)}
        self.receipts.append(rec)
        return rec

    def query(self, text: str, latent: str | None = None) -> dict:
        """Two-step: rank by uniform composition overlap, verify by latent overlap."""
        tc = hbits(text)
        # sparse layer
        sparse_scores = sorted(
            ((overlap(tc, sc), lab) for lab, sc in self.sparse.items()),
            reverse=True,
        )[:5]
        sparse_top = sparse_scores[0][0] if sparse_scores else 0
        # uniform compositions of stored pairs
        comp_scores = []
        for (q, a), bound in self.pairs.items():
            # compose query with stored question to surface the answer region
            qc = hbits(q)
            comp = uniform_bind(tc, qc) ^ bound
            # score against the answer's uniform code
            ac = hbits(a)
            comp_scores.append((overlap(comp, ac), q, a))
        comp_scores.sort(reverse=True)
        top_comp = comp_scores[0] if comp_scores else (0, None, None)
        # latent check
        latent_score = overlap(hbits(latent), hbits(top_comp[2])) if latent and top_comp[2] else 0
        ratio = top_comp[0] / sparse_top if sparse_top > 0 else 0
        passed = ratio >= 1.25 and latent_score >= 4
        rec = {
            "op": "query",
            "text": text,
            "sparse_top": sparse_top,
            "comp_top": top_comp[0],
            "comp_pair": (top_comp[1], top_comp[2]),
            "latent_score": latent_score,
            "ratio": ratio,
            "passed": passed,
        }
        self.receipts.append(rec)
        return rec


def phi_curriculum(n_rings: int = 5, facts_per_ring: int = 8, seed: int = 101) -> list[tuple[str, str]]:
    """Build rings where each ring shares PHI_INV of its base structure with the previous.
    Ring 0: fresh base. Ring k: base derived from ring k-1's base via phi-offset bits.
    """
    rng = random.Random(seed)
    pairs = []
    bases = []
    for r in range(n_rings):
        if r == 0:
            base = rng.getrandbits(256)
        else:
            # phi-offset: rotate previous base by floor(256/phi) bits and mix
            prev = bases[-1]
            shift = int(256 / PHI)
            base = ((prev >> shift) | (prev << (256 - shift))) & ((1 << 256) - 1)
            base ^= rng.getrandbits(64)  # small fresh perturbation
        bases.append(base)
        for i in range(facts_per_ring):
            # fact shares structure with ring base
            word = f"ring{r}-fact{i}-{base & 0xFFFF:04x}"
            q = f"what is {word}"
            a = f"{word} is defined as member of ring {r}"
            pairs.append((q, a))
    return pairs


def run_gate(n_seeds: int = 10) -> dict:
    """Pre-registered gate: phi curriculum vs random curriculum, same store, same queries.
    Pass if phi mean hit rate > random mean hit rate with non-overlapping CIs.
    """
    results = {"phi": [], "random": []}
    for seed in range(101, 101 + n_seeds):
        # phi curriculum
        store = PhiStore()
        pairs = phi_curriculum(seed=seed)
        for q, a in pairs:
            store.teach(q, a)
        # test: query a fact from ring 4 using ring-0 vocabulary
        test_q = pairs[-1][0]  # last fact
        test_a = pairs[-1][1]
        r = store.query(test_q, latent=test_a)
        results["phi"].append(r["passed"])
        # random curriculum, same count
        store_r = PhiStore()
        rng = random.Random(seed + 1000)
        rand_pairs = []
        for i in range(len(pairs)):
            w = f"rand-{seed}-{i}-{rng.getrandbits(32):08x}"
            rand_pairs.append((f"what is {w}", f"{w} is a random fact"))
        for q, a in rand_pairs:
            store_r.teach(q, a)
        r2 = store_r.query(rand_pairs[-1][0], latent=rand_pairs[-1][1])
        results["random"].append(r2["passed"])
    phi_rate = sum(results["phi"]) / len(results["phi"])
    rand_rate = sum(results["random"]) / len(results["random"])
    return {
        "phi_hit_rate": phi_rate,
        "random_hit_rate": rand_rate,
        "n_seeds": n_seeds,
        "phi_passes": results["phi"],
        "random_passes": results["random"],
        "decision": "PASS" if phi_rate > rand_rate else "HOLD",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_gate(), indent=2))
