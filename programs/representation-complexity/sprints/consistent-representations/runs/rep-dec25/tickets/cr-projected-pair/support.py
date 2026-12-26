"""Exact support expansion, collision checks, and the two edge counts."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

DELTA = Q(1, 2**32)
BASE = 1+DELTA/2


def weight_polynomial(indices, adj, k):
    """Coefficients of sum over admissible sets of (T-1)^|S|."""
    from math import comb
    result = Counter()
    s = indices
    while True:
        if allowed(s, adj, k):
            for j in range(s.bit_count()+1):
                result[j] += comb(s.bit_count(), j)*(-1)**(s.bit_count()-j)
        if not s:
            break
        s = (s-1) & indices
    return {j: c for j, c in result.items() if c}


def allowed(mask, adj, k):
    while mask:
        comp = mask & -mask
        fringe = comp
        while fringe:
            bit = fringe & -fringe
            fringe ^= bit
            new = adj[bit.bit_length()-1] & mask & ~comp
            comp |= new
            fringe |= new
        if comp.bit_count() >= k:
            return False
        mask ^= comp
    return True


def block(b, step):
    k = 2*b
    ell = k-1
    side = 1 << (b-1)
    n = 2*side-1
    adj = [0]*n
    for i in range(1, n):
        parent = (i-1)//2
        adj[parent] |= 1 << i
        adj[i] |= 1 << parent
    # A regular small multigraph with one single and one double neighbor.
    edges = {(i, i): 2 for i in range(side)}
    edges.update({(i, (i+step) % side): 1 for i in range(side)})
    active = [0]*n
    paths = {}
    for (i, j), m in edges.items():
        sites = 0
        for end in (n+i, n+side+j):
            while end:
                end = (end-1)//2
                sites |= 1 << end
        assert sites.bit_count() == ell
        paths[i, j] = sites
        for site in range(n):
            if sites & (1 << site):
                active[site] += m
    scales = set()
    for path in paths.values():
        eps = Q(1)
        for v, q in enumerate(active):
            if path & (1 << v):
                eps *= DELTA/(2*q*BASE)
        scales.add(eps)
    assert len(scales) == 1
    eps = scales.pop()
    # Invert the restrictions in the opposite order. Each allowed support
    # contributes one signed copy of every subset. Supersets are summed first.
    cap = 1 << n
    mult = [int(allowed(u, adj, k)) for u in range(cap)]
    for bit in (1 << j for j in range(n)):
        for u in range(cap):
            if not u & bit:
                mult[u] -= mult[u | bit]
    pure = weight_polynomial(cap-1, adj, k)
    outside = None
    for path in set(paths.values()):
        ban = path
        for site in range(n):
            if path & (1 << site):
                ban |= adj[site]
        g = weight_polynomial((cap-1) ^ ban, adj, k)
        if outside is None:
            outside = g
        assert outside == g
    hi = max(pure)
    lo = min(outside)+ell
    assert hi > max(outside)+ell
    # Group by internal paths, which can coincide on sibling pairs.
    cells = {path: [e for e in edges if paths[e] == path] for path in set(paths.values())}
    bound = max(sum(edges[e] for e in cell) for cell in cells.values())
    shifts = [j for j in range(-bound, bound+1) if j]
    degrees = set(pure) | {j+ell for j in outside}
    keys = [(j, 0) for j in degrees]
    keys += [(j+ell, a) for j in outside for a in shifts]
    base = {(j, a): BASE**j*(1+a*eps) for j, a in keys}
    assert len(set(base.values())) == len(keys)
    for a in shifts:
        ratio = base[hi, 0]/base[lo, a]
        assert [(x, y) for x, y in product(keys, repeat=2) if base[x]/base[y] == ratio] == [
            ((hi, 0), (lo, a))]
    terms = []
    for u, c in enumerate(mult):
        if c:
            terms.append((u.bit_count(), c, [e for e in edges if u & paths[e] == paths[e]]))
    words = range(1 << (2*side)) if b == 3 else range(0, 1 << (2*side), 2053)
    zeros = 0
    allzero = 0
    for x in words:
        signs = {(i, j): m*(-1)**(((x >> i) ^ (x >> (side+j))) & 1)
                 for (i, j), m in edges.items()}
        counts = Counter(sum(signs[e] for e in cell) for cell in cells.values())
        zeros += counts[0]
        allzero += int(counts[0] == len(cells))
        truth = Counter()
        for size, c, included in terms:
            truth[size, sum(signs[e] for e in included)] += c
        predicted = Counter({(j, 0): c for j, c in pure.items()})
        for a, count in counts.items():
            for j, c in outside.items():
                predicted[j+ell, a] += c*count
                predicted[j+ell, 0] -= c*count
        assert truth == predicted
        # Extract all nonzero counts using the unique ratios. Remove the
        # corresponding linear responses to leave the background exactly.
        for a in shifts:
            observed = truth[hi, 0]*truth[lo, a]
            normalizer = pure[hi]*outside[lo-ell]
            assert observed == counts[a]*normalizer
            count = observed // normalizer
            for j, c in outside.items():
                truth[j+ell, a] -= c*count
                truth[j+ell, 0] += c*count
        assert truth == Counter({(j, 0): c for j, c in pure.items()})
    if step == 2:
        assert zeros
        if b == 3:
            assert allzero
    print("height", b, "shift", step, "words", len(words), "candidate bases", len(keys),
          "top background", hi, "lowest shifted", lo, "zero cells", zeros, "all-zero words", allzero)


if __name__ == "__main__":
    for height in [3, 4]:
        for offset in [1, 2]:
            block(height, offset)
