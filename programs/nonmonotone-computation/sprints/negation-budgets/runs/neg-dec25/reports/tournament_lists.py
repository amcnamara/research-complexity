"""Checks for the finite prefix charge and the list-size bounds. Standard library only."""
from itertools import permutations, product
from math import comb
from fractions import Fraction as F


def prefix_charge():
    # At each nonempty active set, allow an arbitrary subset of its labels to fire.
    # An individual choice may persist even if the rest of its list vanishes.
    menus = [[b for b in range(8) if not b & ~a] for a in range(8)]
    rows = broken = protected = 0
    for table in product(*menus):
        keep = {}
        for a, bits in enumerate(table):
            for b in range(8):
                if not a & ~b:
                    bits &= table[b]
            keep[a] = bits
        for order in permutations((1, 2, 4)):
            chain = [order[0], order[0] | order[1], 7]
            for cap in (1, 2, 3):
                said = [table[a] if table[a].bit_count() <= cap else 0 for a in chain]
                hits = sum((a & b).bit_count() for a, b in zip(chain, said[1:]))
                ok = sum(bool(b and keep[a]) for a, b in zip(chain, said))
                assert ok <= 1 + hits
                protected += ok
                broken += sum(map(bool, said)) > 1 + hits
                rows += 1
    assert broken > 0  # The assertion without persistence fails.
    return rows, protected, broken


def conditioned():
    rows = 0
    for n in range(1, 17):
        for a in range(1, n+1):
            for q in range(n+1):
                counts = [comb(q, i)*comb(n-q, a-i) for i in range(min(a, q)+1)]
                assert sum(counts) == comb(n, a)
                assert n*sum(i*c for i, c in enumerate(counts)) == a*q*comb(n, a)
                rows += 1
    return rows


def bins():
    # Rational checks for the reciprocal endpoint. We only use the weaker
    # 1/(3h) lower bound from the adjacent bin and the 2/h^3 tail loss.
    rows = 0
    for k in range(2, 17):
        for h in (8*k, 10*k, 100*k):
            weights = [F(1, k)-F(1, h*h)]*(k-1)+[F(1, k)+F(k-1, h*h)]
            assert sum(weights) == 1 and min(weights) > 0
            for j in range(k):
                prob = weights[j]*(1-F(2, h**3))
                if j+1 < k:
                    prob += weights[j+1]*F(1, 3*h)
                assert prob >= F(1, k)
                rows += 1
    return rows


if __name__ == "__main__":
    print("chains, protected entries, failures without persistence", *prefix_charge())
    print("conditional hit counts", conditioned())
    print("endpoint bin inequalities", bins())
