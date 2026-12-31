"""Finite checks on the contact incidence and the two opposed slacks."""
from itertools import combinations

counts = [0, 0, 0, 0]
for d in range(2, 7):
    words = range(1 << d)
    bits = [1 << i for i in range(d)]
    coords = bits + [i | j for i, j in combinations(bits, 2)]
    price = {a: [2*d*int(a & u == u)-a.bit_count() for u in coords]
             for a in words if a}
    for x in words:
        if not x:
            continue
        hit = [c for c in price if (x & c).bit_count() == 1]
        for a, pa in price.items():
            if a & x:
                continue
            counts[0] += 1
            free = [u for u in bits if not u & x]
            for c in hit:
                counts[1] += 1
                for u, p, q in zip(coords, pa, price[c]):
                    assert p and q
                    b = int(q > 0)
                    # Normalize by rise times the absolute slope.
                    lo, hi = max(-p, 0), max(p, 0)
                    rise = lo*b + hi*(1-b)
                    fall = lo*(-b) + hi*(b-1)
                    assert rise >= 0 and rise + fall == 0
                    seen = rise if p < 0 else p-rise
                    assert seen == abs(p)*int(c & u == u)
                    counts[2] += 1
            for j in range(len(free)+1):
                for kept in combinations(free, j):
                    mask = sum(kept)
                    for word in words:
                        if word & mask == word:
                            assert sum(c & mask == word for c in hit) == (
                                x.bit_count() * 2**(len(free)-j))
                            counts[3] += 1

# Exact thinning probability after rescaling by (2T)^(r+1).
for t in range(1, 65):
    for r in range(t):
        assert 4*t*(2*t-1)**r >= (2*t)**(r+1)
print("probes, contacts, coordinates, projection fibers", *counts)
print("thinning comparisons", 64*65//2)
