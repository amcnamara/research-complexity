"""Exact fixed-family checks for symmetry.md, with no optimization routines."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod

checked = Counter()


def polybin(s, u):
    return prod(s-i for i in range(u)) // factorial(u)


def mom(s, t):
    return Q(t, s) if s else Q(0), Q(t*(t-1), s*(s-1)) if s > 1 else Q(0)


def g(x):
    return Q((x-1)*(x-2), 2)


def size_change(s, t, y, l):
    # l is the assigned count of selected labels, 0 <= l <= assigned size y.
    h = []
    for j in range(t+1):
        c = Q(comb(l, j), comb(s, t))
        old = c * polybin(s-l, t-j)
        new = c * polybin(y-l, t-j)
        # Telescope a falling factorial, factoring out s-y exactly once.
        e = c * sum(prod(s-l-i for i in range(a)) *
                    prod(y-l-i for i in range(a+1, t-j))
                    for a in range(t-j)) / factorial(t-j)
        assert new >= 0 and old == new + (s-y)*e
        h.append((old, new, e))
    return h


def formal():
    for s in range(11):
        for t in range(min(5, s)+1):
            p, q = mom(s, t)
            for y in range(14):
                for l in range(y+1):
                    hs = size_change(s, t, y, l)
                    assert sum(h[0] for h in hs) == 1
                    assert sum(j*h[0] for j, h in enumerate(hs)) == p*l
                    assert sum(comb(j, 2)*h[0] for j, h in enumerate(hs)) == q*comb(l, 2)
                    checked["moment_cases"] += 1
                    checked["signed_cases"] += any(h[0] < 0 for h in hs)


def uniform_fixture(s, t):
    n = sum(s)
    assert n == 3*sum(t)
    ids = tuple(a for a, size in enumerate(s) for _ in range(size))
    groups = [[i for i, j in enumerate(ids) if j == a] for a in range(len(s))]
    masks = [sum(m, ()) for m in product(*(combinations(c, j) for c, j in zip(groups, t)))]
    p, q = zip(*(mom(ss, tt) for ss, tt in zip(s, t)))

    def pair(i, j):
        return q[i] if i == j else p[i]*p[j]

    bad = [tuple((i+a) % len(s) for i in range(n)) for a in range(len(s))]
    bad.extend([(i,)*n for i in range(len(s))])
    for e in [ids] + bad:
        y = [e.count(a) for a in range(len(s))]
        for v in product((0, 1), repeat=n):
            l = [sum(bit for bit, a in zip(v, e) if a == b) for b in range(len(s))]
            h = [size_change(*u) for u in zip(s, t, y, l)]
            for f in [0, 1, 2]:
                actual = sum(g(f+sum(v[i] for i in mask)) for mask in masks)/len(masks)
                base = err = Q(0)
                for j in product(*(range(ti+1) for ti in t)):
                    weight = [x[b] for x, b in zip(h, j)]
                    loss = g(f+sum(j))
                    base += loss*prod(x[1] for x in weight)
                    for a, z in enumerate(weight):
                        diff = sum(int(i == a)-int(b == a) for i, b in zip(ids, e))
                        err += (loss*diff*z[2]*prod(x[0] for x in weight[:a])
                                * prod(x[1] for x in weight[a+1:]))
                assert base >= 0
                for i in range(n):
                    err += v[i]*(f-1)*(p[ids[i]]-p[e[i]])
                    for j in range(i):
                        err += v[i]*v[j]*((pair(ids[i], ids[j])-pair(e[i], ids[j]))
                                           + (pair(e[i], ids[j])-pair(e[i], e[j])))
                assert actual == base + err
                checked["conditional_entries"] += 1
                checked["nonzero_errors"] += bool(err)


def blocks():
    for s in [6, 7, 15, 21, 51, 90, 257]:
        for t in [6, s]:
            p, q = mom(s, t)
            lo = 6
            for l in range(6, 301):
                if l > 11*lo//10:
                    lo = l
                hi = 11*lo//10
                base = 1 - p*hi + q*comb(lo, 2)
                assert base >= 1 - Q(11, 10)*p*lo + Q(25, 72)*(p*lo)**2 > 0
                assert (base+p*(hi-l)+q*(comb(l, 2)-comb(lo, 2))
                        == 1-p*l+q*comb(l, 2))
                checked["large_blocks"] += 1


def levels():
    # Bands of ratios for (2)-(3), with arbitrarily close and far scales.
    xi = Q(1, 32)
    for m in [2, 3, 4, 5]:
        n = comb(m, 2)
        fractions = [(xi/4)**j for j in range(1, n+2)]
        for z in (Q(1), Q(9, 10), Q(1, 16), Q(1, 128), Q(1, 2**160)):
            root = [z**j*h for j in range(n) for h in (xi, 2*xi, Q(1))]
            vals = root[:]
            for _ in range(n):
                r = max(vals)
                assert r > 0
                alpha = next(a for a in fractions if all(not (a*r/2 <= x <= a*r) for x in vals))
                updated = [min(x, max(0, alpha*r-x)) for x in vals]
                assert all(y in (0, x) for x, y in zip(vals, updated))
                if max(updated) == 0:
                    assert min(root) >= fractions[-1]*r
                    break
                vals = updated
            else:
                raise AssertionError("no successful level")
            checked["band_lists"] += 1


if __name__ == "__main__":
    formal()
    uniform_fixture((3, 2, 1), (1, 1, 0))
    uniform_fixture((4, 2, 0), (2, 0, 0))
    blocks()
    levels()
    print(dict(checked))
