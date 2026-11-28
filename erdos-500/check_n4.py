"""Independent check for Erdos 500, n=4.

This check uses only Python and exact arithmetic.
It does not use Lean, and it does not use the paper.
It recomputes ieCount from its definition, counts safe
families by brute force, and compares the two.
"""
import itertools
from math import comb

n = 4
verts = list(range(n))
triples = [set(c) for c in itertools.combinations(verts, 3)]
blocks = [set(c) for c in itertools.combinations(verts, 4)]

def forced(T):
    out = set()
    for S in T:
        for t in itertools.combinations(sorted(S), 3):
            out.add(frozenset(t))
    return out

def ie_count(q):
    total = 0
    # sum over all subsets T of blocks
    for r in range(len(blocks) + 1):
        for T in itertools.combinations(blocks, r):
            u = len(forced(T))
            if u > q:
                continue
            total += ((-1) ** r) * comb(len(triples) - u, q - u)
    return total

def is_safe(H):
    # H is a set of frozenset triples
    for S in blocks:
        need = {frozenset(t) for t in itertools.combinations(sorted(S), 3)}
        if need.issubset(H):
            return False
    return True

print(f"n={n} triples={len(triples)} blocks={len(blocks)}")
for q in [1, 2, 3, 4]:
    ie = ie_count(q)
    # brute force safe count
    safe = 0
    for H in itertools.combinations([frozenset(t) for t in triples], q):
        if is_safe(set(H)):
            safe += 1
    print(f"q={q} ieCount={ie} safeCount={safe} match={ie == safe}")

value = sum(1 for q in range(1, len(triples) + 1) if ie_count(q) > 0)
print(f"value={value}")
print(f"ex_3(4, K4^3) by brute force max safe size={max((len(H) for r in range(len(triples) + 1) for H in itertools.combinations([frozenset(t) for t in triples], r) if is_safe(set(H))), default=0)}")
print("expected: ieCount 4, 6, 4, 0; value 3")
assert [ie_count(q) for q in [1, 2, 3, 4]] == [4, 6, 4, 0]
assert value == 3
print("PASS")
