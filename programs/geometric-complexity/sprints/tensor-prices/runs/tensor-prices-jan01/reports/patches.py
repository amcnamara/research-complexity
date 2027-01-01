"""Finite controls for an interior probe, in pair coordinates. No lift search."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def controls():
    r, k = 3, 9
    pairs = list(combinations(range(k), 2))
    masks = list(combinations(range(k), r))
    forms = set()
    R = r * (r - 1)
    for bits in product((0, 1), repeat=k):
        for s, t in product((0, 1), repeat=2):
            a = tuple(2*t*(1-s) + r*(s-t)*(bits[i]+bits[j])
                      + R*bits[i]*bits[j] for i, j in pairs)
            if any(a):
                forms.add(a)
    # A much smaller cap suffices for this test on rays and pure masks.
    cap = 4
    tau = F(1, 4*R*r*r*cap)
    uniform = F(comb(r, 2), len(pairs))
    lookup = {p: i for i, p in enumerate(pairs)}
    indices = [[lookup[e] for e in combinations(mask, 2)] for mask in masks]
    # The random part of the interior perturbation here sits at one pure mask.
    counts = dict(positive=0, negative=0, ties=0, losing=0)
    for a in forms:
        mu = uniform * sum(a) / R
        vals = [F(sum(a[i] for i in ids), R) for ids in indices]
        assert min(vals) >= 0 and max(vals) <= r*r and mu > 0
        center = (mu+vals[0])/2
        for v in vals:
            z = (v+tau*center)/(1+tau)
            assert z >= tau/(2*len(masks)*(1+tau))
            counts["positive"] += 1
        for x in a:
            if x == 0:
                continue
            # Choose the sign of one unit ray to make this word negative.
            mass = F(-1 if x > 0 else 1, comb(r, 2))
            tilted = F(-abs(x), R) + tau*mass*center
            assert tilted <= F(-3, 4*R)
            counts["negative"] += 1
    # A body with large readings and several tied maximum values.
    # A tested row with the wrong absolute accuracy can pass a relative test.
    for ids in indices:
        for scale in (1, 2**200):
            q = [scale * (int(i in ids) + tau*(uniform + int(i in indices[0]))/2)
                 for i in range(len(pairs))]
            best = max(q)
            for v in q:
                counts["ties" if v == best else "losing"] += 1
                if scale > 1 and best-v > scale/2:
                    assert F(1, 2**150)*(best-v) > 1
    # Standalone test of a first nonzero block, with later bits free only
    # after stopping. A cube segment can accept a fractional suffix of a
    # forbidden prefix even when it rejects both padded binary points.
    base = 32
    checks = 0
    for seq in product(range(-5, 6), repeat=4):
        first = 0
        total = 0
        for c in seq:
            if not first:
                first = c
            total = total*base+c
            assert (total > 0) == (first > 0) and (total < 0) == (first < 0)
            checks += 1
    def in_triangle(u, v):
        return 0 <= u <= 1 and u/2 <= v <= 1-u/2
    assert in_triangle(F(1), F(1, 2))
    assert not any(in_triangle(F(1), F(j)) for j in (0, 1))
    print("nonzero forms", len(forms), counts, "prefixes", checks)


if __name__ == "__main__":
    controls()
