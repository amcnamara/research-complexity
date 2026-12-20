"""Finite interactive overlap tests. Integer tuple records and rational masses."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2


def project(law, key):
    out = defaultdict(F)
    for row, mass in law.items():
        out[key(row)] += mass
    return out


def entropy(weights):
    return -sum(float(p)*log2(p) for p in weights if p)


def H(law, *keys):
    return entropy(project(law, lambda r: tuple(key(r) for key in keys)).values())


def mi(law, x, y, *cond):
    return H(law, x, *cond)+H(law, y, *cond)-H(law, x, y, *cond)-H(law, *cond)


def dist(p, q):
    return sum(abs(p.get(k, 0)-q.get(k, 0)) for k in set(p) | set(q))/2


def bitstrings(n):
    return list(product(range(2), repeat=n))


def protocol(kind, n):
    l = n//2
    words = bitstrings(n)
    requests = [s for s in words if sum(s) == l]
    complex_case = kind != "differences"
    aux = bitstrings(2) if complex_case else [(0, 0)]
    masks = bitstrings(l) if complex_case else [(0,)*l]
    law = defaultdict(F)
    pair = F(1, len(words)*len(requests))
    wt = pair/(2*len(aux)*len(masks))
    for x, s, c, (a, b), mask in product(words, requests, range(2), aux, masks):
        if not complex_case:
            t = tuple(v ^ x[0] for v in x[1:])+tuple(v ^ s[0] for v in s[1:])
            guess = [(s[0] ^ c ^ v) for v in (0,)+t[:n-1]]
        else:
            t1 = x[0] ^ a
            t2 = s[t1] ^ b
            t3 = x[1+t2] ^ a
            t4 = s[2+t3] ^ b
            t = t1, t2, t3, t4
            guess = [t1 ^ c, t3 ^ c, b ^ t3, t2 ^ t3 ^ b]
        indices = [i for i in range(n) if s[i]]
        z = [None]*n
        for j, i in enumerate(indices):
            if kind == "erasure" and mask[j]:
                z[i] = 2
            else:
                z[i] = guess[i] ^ (mask[j] if kind == "noise" else 0)
        law[x, s, c, a, (b, mask), t, tuple(z)] += wt

    def target(r):
        x, s, *_, z = r
        out = pair
        for i in range(n):
            if s[i]:
                if kind == "differences":
                    out *= int(z[i] == x[i])
                elif kind == "erasure":
                    out *= F(int(z[i] in (x[i], 2)), 2)
                else:
                    out *= F(3 if x[i] == z[i] else 1, 4)
        return out
    def selected(r):
        return r[0], r[1], r[6]
    actual = project(law, selected)
    good = {r: p*min(1, target(r)/actual[selected(r)]) for r, p in law.items()}
    mass = sum(good.values())
    tilted = {r: p/mass for r, p in good.items() if p}
    return law, tilted, mass


def check(kind, n):
    law, Q, mass = protocol(kind, n)
    X, S, C, A, B, T, Z = (lambda r, j=j: r[j] for j in range(7))
    tol = 1e-9
    loss = -log2(mass)
    whole = lambda r: (S(r), Z(r))
    dep = mi(Q, X, whole, C, T)
    assert abs(mi(law, X, whole, C, T)) < tol
    assert dep < loss+tol
    bits = n-1 if kind == "differences" else 2
    cf = mi(Q, X, T, S, C, B)
    cr = mi(Q, S, T, X, C, A)
    assert max(cf, cr) < bits+tol
    assert mass*cf <= mi(law, X, T, S, C, B)+1+tol
    assert mass*cr <= mi(law, S, T, X, C, A)+1+tol
    naive = mixed = 0
    fw = rev = 0
    tv = F(0)
    for i in range(n):
        xi = lambda r: X(r)[i]
        si = lambda r: S(r)[i]
        local = lambda r: (si(r), Z(r)[i])
        u = lambda r: (C(r), T(r), X(r)[:i])
        naive += mi(Q, xi, local, C, T)
        mixed += mi(Q, xi, local, u)
        fw += 1-H(Q, xi, u)+H(Q, u)
        rev += 1-H(Q, si, u)+H(Q, u)  # all tests use half the positions
        base = project(Q, u)
        pos = project(Q, lambda r: (u(r), xi(r)))
        obs = project(Q, lambda r: (u(r), local(r)))
        original = project(Q, lambda r: (xi(r), local(r)))
        independent = defaultdict(F)
        for (k, y), p in obs.items():
            for x in range(2):
                independent[x, y] += p*pos[k, x]/base[k]
        tv += dist(original, independent)
    assert mixed <= dep+tol
    assert fw <= cf+2*loss+tol
    assert rev <= cr+2*loss+log2(n+1)+tol
    assert float(tv)**2 <= n*mixed+tol
    if kind == "differences":
        assert mass == F(1, 2)
        assert abs(naive-n) < tol and abs(mixed-1) < tol
    print(kind, n, "mass", mass, "naive / mixed / joint",
          *(round(x, 7) for x in [naive, mixed, dep]))


if __name__ == "__main__":
    for size in [2, 4, 6]:
        check("differences", size)
    for channel in ["erasure", "noise"]:
        check(channel, 4)
