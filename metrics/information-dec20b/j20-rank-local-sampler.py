"""Exact synchronization and interpolation controls with one-step visible signs."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

A = (-1, 1)
S = (-1, 0, 1)
tau = F(1, 100)
keep = 1 - tau


def update(m, a):
    """Hidden sign of mean m, emit it, then evolve to mean half the sign."""
    p = (1 + keep*a*m) / 2
    return p, (keep*a+m)/(4*p)


def word(m, u):
    total = F(1)
    for a in u:
        p, m = update(m, a)
        total *= p
    return total, m


def direct(g, n):
    """Mean prior on hidden sign is zero. Last flag count capped above g."""
    tab = {((), F(0), 0): F(1)}
    checks = splits = 0
    for _ in range(n):
        out = defaultdict(F)
        for (u, m, lag), p in tab.items():
            assert abs(m) <= 1
            for a in A:
                clean = keep * (1 + m*a) / 2
                out[u+(a,), F(a, 2), 0] += p*clean
                if lag == g-1:
                    # Ordinary replacement sends m to m/2. Success sends
                    # m to 0, so the residual needs the entire m.
                    out[u+(a,), F(0), g] += p*tau/4
                    out[u+(a,), m, g] += p*tau/4
                    splits += 1
                else:
                    out[u+(a,), m/2, min(g, lag+1)] += p*tau/2
        mass, signal = defaultdict(F), defaultdict(F)
        for (v, m, lag), p in out.items():
            mass[v] += p
            signal[v] += p*m
        assert sum(mass.values()) == 1
        for v in mass:
            p, m = word(F(0), v)
            assert mass[v] == p and signal[v] == p*m
            checks += 1
        tab = out
    return checks, splits


def weights(m):
    assert -1 <= m <= 1
    return {(s): (1+s*m)/2 for s in A}


def finite(g):
    """Use exact g-step reset directly, with the endpoints and zero."""
    beta = (tau/2)**g/4
    labels = marked = overflow = failures = 0
    for age in range(2*g-1):
        for x, u in product(S, product(A, repeat=age)):
            labels += 1
            p0, m0 = word(x, u)
            total = F(0)
            for a in A:
                v = u+(a,)
                p1, m1 = word(x, v)
                assert update(m0, a) == (p1/p0, m1)
                total += p1/p0
                if len(v) >= g:
                    residual = weights(m1/(1-beta))
                    assert sum(residual.values()) == 1
                    assert (1-beta)*sum(j*d for j, d in residual.items()) == m1
                    marked += 1
                if len(v) == 2*g-1:
                    l, h = v[:g], v[g:]
                    d = weights(word(x, l)[1])
                    den = sum(d[j]*word(j, h)[0] for j in A)
                    adjusted = sum(d[j]*word(j, h)[0]*word(j, h)[1] for j in A)
                    naive = sum(d[j]*word(j, h)[1] for j in A)
                    assert adjusted == den*m1
                    failures += naive != m1
                    overflow += 1
            assert total == 1
    assert failures > 0 or g == 1
    return labels, marked, overflow, failures


def synchronize(g):
    p = F(1, 2*g)
    assert (1-p)**(g-1)*p >= F(1, 4*g)
    for initial in range(2*g-1):
        age = initial
        for _ in range(g-1):
            age = age+1 if age < 2*g-2 else g-1
        assert g-1 <= age <= 2*g-2
    return 2*g-1


if __name__ == "__main__":
    print("direct weighted words and branches", [sum(v) for v in zip(
        *(direct(g, 7) for g in range(1, 5)))])
    print("labels, marked, overflow, naive failures", [sum(v) for v in zip(
        *(finite(g) for g in range(1, 5)))])
    print("starting ages", sum(synchronize(g) for g in range(1, 101)))
