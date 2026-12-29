"""Check the one-step variant on all hypergraphs on four labeled literals."""
from collections import Counter
from itertools import combinations
from math import comb


def subsets(e):
    return tuple(frozenset(t) for j in range(len(e)+1) for t in combinations(sorted(e), j))


def audit():
    ground = subsets(range(4))
    parts = {e: subsets(e) for e in ground}
    k = 2
    counts = Counter()
    # Cache the layers to make the mixed-arity run inexpensive.
    layers = {}
    for r in range(1, 5):
        pool = [e for e in ground if len(e) == r]
        for mask in range(1 << len(pool)):
            F = frozenset(e for i, e in enumerate(pool) if mask & (1 << i))
            A = set()
            cap = Counter()
            for e in pool:
                if e in F and all(cap[b] < k**(r-len(b)) for b in parts[e]):
                    A.add(e)
                    cap.update(parts[e])
            tight = {c for c, value in cap.items() if value == k**(r-len(c))}
            assert all(any(c <= e for c in tight) for e in F)
            for c in tight:
                ext = [e-c for e in A if c <= e]
                assert len(ext) == k**(r-len(c))
                for b in ground:
                    assert sum(b <= s for s in ext)*k**len(b) <= len(ext)
            for b in ground:
                for j in range(len(b), r+1):
                    n = sum(b <= c and len(c) == j for c in tight)
                    assert n <= comb(r-len(b), j-len(b))*k**(j-len(b))
                    counts["conditional"] += bool(n and b and j > len(b))
            layers[r, F] = tight
    for mask in range(1 << (len(ground)-1)):
        G = set()
        for r in range(1, 5):
            F = frozenset(e for i, e in enumerate(ground[1:]) if len(e) == r and mask & (1 << i))
            G.update(layers[r, F])
        counts["empty"] += frozenset() in G
        counts["families"] += 1
        for b in ground:
            for j in range(len(b), 5):
                n = sum(b <= c and len(c) == j for c in G)
                assert n <= sum(comb(r-len(b), j-len(b)) for r in range(max(j, 1), 5))*k**(j-len(b))
    assert counts["conditional"] and counts["empty"]
    print(dict(counts))


if __name__ == "__main__":
    audit()
