"""Exact finite checks for single-frequency fibers with one exceptional mask."""
from itertools import product
from math import comb


def fiber(r):
    pin = 0
    h = 2*r - 1
    fillers = set(range(1, r+1))
    free = set(range(r+1, 3*r))
    edges = [(i % r + 1, (i+1) % r + 1) for i in range(h)]
    counts = None
    pairs = 0
    rows = 0
    for code in range(1 << h):
        m = code.bit_count()
        if m > r:
            continue
        a = {r+1+i for i in range(h) if code >> i & 1}
        special = a | (fillers - {j for _, j in edges[:m]})
        masks = [{pin} | (fillers - {i}) for i, _ in edges[:m]]
        masks += [{pin, x} | (fillers - {i, j})
                  for x, (i, j) in zip(sorted(free - a), edges[m:], strict=True)]
        assert all(len(z) == r and pin in z and len(free & z) <= 1 for z in masks)
        assert pin not in special and len(special) == r and special & free == a
        masks.append(special)
        assert len(set(map(frozenset, masks))) == len(masks) == 2*r
        cnt = tuple(sum(i in z for z in masks) for i in range(3*r))
        if counts is None:
            counts = cnt
        assert cnt == counts
        for i in range(1, 3*r):
            assert cnt[i] - sum({pin, i} <= z for z in masks) == (i in special)
        pairs += 1 << (h-m)
        rows += 1
    assert pairs == sum(comb(h, s) << (h-s) for s in range(r+1))
    assert (3**h-pairs) * 9**(r-1) <= 3**h * 8**(r-1)
    return rows


def replacement(k):
    bits = list(product(range(2), repeat=k))
    count = 0
    for a, z, x, s, t in product(bits, bits, bits, range(2), range(2)):
        def g(v):
            j = sum(b*c for b, c in zip(v, x))
            return t*(1-s) + (s-t)*j + j*(j-1)//2
        ds = [int(u != v) for u, v in zip(a, z)]
        terms = [ds[i]+(s-t)*x[i]*(a[i]-z[i]) for i in range(k)]
        for i in range(k):
            for j in range(i+1, k):
                terms += [ds[i]+x[i]*x[j]*(a[i]-z[i])*a[j],
                          ds[j]+x[i]*x[j]*z[i]*(a[j]-z[j])]
        assert min(terms) >= 0 and g(z)+sum(terms) == g(a)+k*sum(ds)
        count += 1
    return count


if __name__ == "__main__":
    print("uniform laws", sum(fiber(r) for r in range(2, 9)))
    print("replacement entries", sum(replacement(k) for k in range(1, 6)))
