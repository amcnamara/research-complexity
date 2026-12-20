"""Finite checks of sparse disclosure and a trapped input support."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from math import log2


def marginal(law, f):
    out = Counter()
    for k, p in law.items():
        out[f(*k)] += p
    return out


def entropy(law, f):
    return -sum(float(w)*log2(w) for w in marginal(law, f).values())


def cond(law, state, data):
    return entropy(law, lambda *v: (state(*v), data(*v))) - entropy(law, data)


def check(n):
    # X bits iid, U is a single fair bit. Y independently reveals each
    # X or is blank. Z is a report of X xor U in the first slot and
    # fresh fair bits later, so XZ is exactly iid.
    words = list(product(range(2), repeat=n))
    law = Counter()
    for x, mask, z in product(words, repeat=3):
        u = x[0] ^ z[0]
        y = tuple(a if b else None for a, b in zip(x, mask))
        law[x, y, u, z] += F(1, 8**n)
    assert set(marginal(law, lambda x, y, u, z: (x, z)).values()) == {F(1, 4**n)}
    delta = cond(law, lambda x, *a: x, lambda x, y, u, z: (y, u)) - cond(
        law, lambda x, *a: x, lambda x, y, u, z: (y, u, z))
    assert abs(delta-.5) < 1e-10
    # Average leakage at the next and at a uniform site.
    slots = [0.0]*n
    uniform = [0.0]*n
    orders = list(permutations(range(n)))
    for order in orders:
        for k, i in enumerate(order):
            def charge(site):
                def data(x, y, u, z):
                    return y, u, tuple(x[j] for j in order[:k])
                return cond(law, lambda x, *a: x[site], data) - cond(
                    law, lambda x, *a: x[site], lambda *v: (data(*v), v[-1]))
            slots[k] += charge(i)/len(orders)
            uniform[k] += sum(charge(j) for j in range(n))/(n*len(orders))
    assert abs(sum(slots)-delta) < 1e-10
    for k in range(n):
        assert abs(uniform[k]-slots[k]*(n-k)/n) < 1e-10
        assert sum(uniform[:k+1]) <= delta+1e-10
    return len(law), delta, uniform


def singular(n):
    # Input and target report agree, old first bit fixed to zero.
    # A noiseless observation at the old input cannot be used unchanged.
    q = Counter()
    for x in product(range(2), repeat=n):
        old = (0,)+x[1:]
        q[old, x, x] += F(1, 2**n)
    assert sum(p for (y, x, z), p in q.items() if y != x) == F(1, 2)
    assert all(y[1:] == x[1:] and x == z for y, x, z in q)


if __name__ == "__main__":
    for n in (2, 3):
        print("n, records, defect, uniform-site conditional leakage:", n, *check(n))
    for n in range(1, 13):
        singular(n)
    print("Singular support shifts:", 12)
