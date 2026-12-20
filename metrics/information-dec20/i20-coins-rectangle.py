"""Exact masses for a rare tape, restored observations and a coupling bound."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, log2, sqrt


def binary_coupling(p, q):
    # Maximal coupling of Bernoulli(p) to Bernoulli(q), returned as a kernel.
    both = min(p, q)
    assert 0 < p < 1
    return ((1-(q-both)/(1-p), (q-both)/(1-p)), (1-both/p, both/p))


def coupling_grid():
    cases = 0
    for i, j, k in product(range(1, 7), repeat=3):
        if i+j+k >= 9:
            continue
        p = {(a, b): F(w, 9) for (a, b), w in zip(
            product(range(2), repeat=2), (i, j, k, 9-i-j-k))}
        floor = min(p.values())
        x, y = p[1, 0]+p[1, 1], p[0, 1]+p[1, 1]
        for u, v in product((F(i, 6) for i in range(7)), repeat=2):
            a, b = binary_coupling(x, u), binary_coupling(y, v)
            q = {(s, t): sum(w*a[g][s]*b[h][t] for (g, h), w in p.items())
                 for s, t in p}
            assert min(q.values()) >= 0 and sum(q.values()) == 1
            assert q[1, 0]+q[1, 1] == u and q[0, 1]+q[1, 1] == v
            chi = sum((q[z]-p[z])**2/p[z] for z in q)
            assert floor*chi <= 8*((u-x)**2+(v-y)**2)
            cases += 1
    return cases


def marginal(law, fn):
    out = Counter()
    for record, p in law.items():
        out[fn(*record)] += p
    return out


def cond(law, a, context):
    pairs = marginal(law, lambda *keys: (a(*keys), context(*keys)))
    base = marginal(law, context)
    return -sum(float(p)*log2(p/base[c]) for (_, c), p in pairs.items())


def rare(n):
    # Lift selects the all-zero ticket and a correct parity guess.
    # Restore Y_1 with an independent fair bit. T is the precursor of W
    # through a binary symmetric channel with crossover 1/4.
    words = list(product(range(2), repeat=n))
    counts = Counter()
    law = Counter()
    for x, y, last, new in product(words, words, range(2), range(2)):
        if sum(y) % 2 != x[0]:
            continue
        j = tuple(z ^ x[0] for z in x[1:])
        v = y[1:]+(last,)
        counts[x, v] += 1
        w = (new,)+y[1:]
        for t in words:
            same = sum(a == b for a, b in zip(t, w))
            law[x, j, w, t, v] += F(3**same, 2**(4*n+1))
    assert set(counts.values()) == {2} and len(counts) == 4**n
    assert sum(law.values()) == 1
    xw = marginal(law, lambda x, j, w, t, v: (x, w))
    assert len(xw) == 4**n and set(xw.values()) == {F(1, 4**n)}
    full = cond(law, lambda x, *args: x, lambda x, j, w, t, v: (j, w))
    actual = cond(law, lambda *args: args[-1], lambda x, *args: x)
    assert abs(full-1) < 1e-9 and abs(actual-n) < 1e-9
    plain = mixed = lost = 0
    for i in range(n):
        state = lambda x, *args: x[i]
        plain += cond(law, state, lambda x, j, w, t, v: (j, t))
        mixed += cond(law, state, lambda x, j, w, t, v: (j, x[:i], t[i:]))
        lost += cond(law, lambda x, j, w, t, v: v[i],
                     lambda x, j, w, t, v: (j, x[:i+1], t[i+1:]))
    h = 2-.75*log2(3)
    assert abs(plain-n) < 1e-9 and abs(mixed-1) < 1e-9
    assert abs(lost-1-(n-1)*h) < 1e-9
    return F(1, 2**(ceil(sqrt(n))+1)), len(law), plain, mixed, actual-lost


if __name__ == "__main__":
    print("Marginal couplings:", coupling_grid())
    for n in range(2, 6):
        print("n, overlap, records, plain, mixed, entropy lost:", n, *rare(n))
