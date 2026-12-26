"""Exact finite controls for a common relabelling and non-independent pairs."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial


def sets(n, k):
    return list(map(frozenset, combinations(range(n), k)))


def image(perm, src):
    return frozenset(perm[i] for i in src)


def two_cuts(n):
    # Reconstruct the fibers by first exposing an image, then the
    # restrictions of the second image on the two resulting parts.
    k = (n+1)//2
    orders = list(permutations(range(n)))
    one = frozenset(range(k))
    checked = 0
    for t in range(max(0, 2*k-n), k+1):
        two = frozenset(range(k-t, 2*k-t))
        fibers = Counter((image(p, one), image(p, two)) for p in orders)
        assert len(fibers) == comb(n, k)*comb(k, t)*comb(n-k, k-t)
        for (first, second), count in fibers.items():
            assert len(first & second) == t
            assert count == (factorial(t)*factorial(k-t)**2*factorial(n-2*k+t))
            checked += 1
    return checked


def triples():
    # On each shore delete a single chosen clone after adding dummies.
    cases = 0
    for h in range(2, 17):
        l, s = divmod(h+1, 3)
        r = 2*h-1
        core = sets(2*l-1, l)
        lifted = []
        for rows in core:
            full = {3*i+u for i in rows for u in range(3)}
            full.update(range(r-2*s, r-s))
            full.remove(min(full))
            assert len(full) == h
            lifted.append(full)
        hist = Counter()
        for a, u in zip(core, lifted):
            for b, v in zip(core, lifted):
                j = len(u & v)
                assert abs(j - 3*len(a & b)) <= 2
                hist[j] += 1
                cases += 1
        assert sum(hist.values()) == len(core)**2
        # Bound the displacements about h/2 without floating point.
        assert sum(w*(2*j-h)**2 for j, w in hist.items()) <= 20*h*len(core)**2
    return cases


def parity():
    # On three letters every relative cycle is even. Subfamilies need
    # not behave independently, even after a full relabelling.
    orders = list(permutations(range(3)))
    even = [p for p in orders if sum(p[i] > p[j] for i, j in combinations(range(3), 2)) % 2 == 0]
    cycles = [(1, 2, 0), (2, 0, 1)]
    pi_prob = Fraction(len(even), len(orders))
    pair = Fraction(sum(p in even and tuple(p[i] for i in t) in even
                        for p in orders for t in cycles), len(orders)*len(cycles))
    assert pair == 2*pi_prob**2
    return pair


if __name__ == "__main__":
    print("two-image fibers:", sum(two_cuts(n) for n in range(2, 8)))
    print("ordered triple lifts on one shore:", triples())
    print("joint even mass:", parity())
