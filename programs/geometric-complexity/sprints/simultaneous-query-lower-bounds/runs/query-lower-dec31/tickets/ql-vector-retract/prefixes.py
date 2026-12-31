"""Exact tests for prefix traces and weighted deletion. No floating arithmetic."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb

from retention import rank

V = [(1, 0, 0), (-2, 0, 0), (0, 1, 0), (1, 1, 0),
     (0, 0, 1), (1, 1, 1), (1, -1, 1)]
m = len(V)
full = (1 << m) - 1
positions = [1 << i for i in range(m)]
ranks = [rank([v for b, v in zip(positions, V) if b & s]) for s in range(full+1)]
closure = [sum(b for b in positions if ranks[s | b] == ranks[s]) for s in range(full+1)]
flats = set(closure)


def traces(order):
    # Exhaust all traces via their least possible subspaces.
    ground = sum(order)
    seen = {}
    sub = ground
    while True:
        basis = 0
        for b in order:
            if sub & b:
                if not (closure[basis] & b):
                    basis |= b
            elif closure[basis] & b:
                break
        else:
            assert ranks[basis] == basis.bit_count() and basis not in seen
            seen[basis] = sub
        if not sub:
            break
        sub = (sub - 1) & ground
    d = ranks[ground]
    assert len(seen) <= sum(comb(len(order), j) for j in range(d+1))
    family = set(seen.values())
    for A in family:
        assert all(A & B in family for B in family)
    prefix = 0
    for b in order:
        prefix |= b
        assert all((ground ^ (prefix & ~U)) in family for U in flats)
    return family


def sums(x):
    out = [0]
    for t in x:
        out.extend([s + t for s in out])
    return out


def maxima():
    count = total = ties = 0
    weights = [10**30, 10**12, 7, 7, 1, 1, 1]
    for g in range(1, full+1):
        order = [b for b in positions if b & g]
        family = traces(order)
        for signs in product((-1, 1), repeat=len(order)):
            x = dict(zip(order, signs))
            unweighted = sums([x.get(b, 0) for b in positions])
            weighted = sums([w*x.get(b, 0) for w, b in zip(weights, positions)])
            best = max(unweighted[s] for s in family)
            wins = [s for s in family if unweighted[s] == best]
            ties += len(wins) > 1
            for s in wins:
                assert all(unweighted[s & ~t] >= 0 for t in family)
                assert all(weighted[s & ~U] >= 0 for U in flats)
                total += 1
            count += 1
    assert count == 3**m - 1
    print("sections and signs", count, "ties", ties, "all maximizers", total)


def thinning():
    # For an independent uniform basis each rank drop has the
    # minimal allowed conditional probability.
    d, theta = 4, Q(1, 3)
    dist = [Q(0)]*d + [Q(1)]
    for t in range(21):
        for k in range(1, d+1):
            moment = sum(p*comb(r, k) for r, p in enumerate(dist))
            assert moment == comb(d, k)*(1-theta*k/d)**t
        nxt = [Q(0)]*(d+1)
        for r, p in enumerate(dist):
            nxt[r] += (1-theta*r/d)*p
            if r:
                nxt[r-1] += theta*r/d*p
        dist = nxt
    print("thinning moments", 21*d)


if __name__ == "__main__":
    counts = [len(traces(order)) for order in permutations(positions)]
    print("orders", len(counts), "range of trace counts", min(counts), max(counts))
    maxima()
    thinning()
