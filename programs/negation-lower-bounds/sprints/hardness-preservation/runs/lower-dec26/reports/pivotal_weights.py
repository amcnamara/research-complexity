"""Small independent checks for the folding and persistence arguments."""

from itertools import combinations, product
from math import comb
from fractions import Fraction


def fold():
    cases = 0
    m = 257
    for k in range(2, 100):
        for slack in range((k - 1) // 2 + 1):
            a = k - 2 * slack + 1
            args = [x * (a - x) % m for x in range(1, k + 1)]
            assert len(set(args)) == (k + 1) // 2 + slack
            cases += 1
    print(cases, "fold sizes")


def thin():
    m, k, slack, d = 11, 7, 1, 3
    a = k - 2 * slack + 1
    args = {x * (a - x) % m for x in range(1, k + 1)}
    hits = []
    for coeff in product(range(m), repeat=d):
        hits.append(sum(sum(b * x**i for i, b in enumerate(coeff)) % m < 4
                        for x in args))
    prob = Fraction(4, m)
    for u in (Fraction(1, 8), Fraction(1, 3), Fraction(1, 2)):
        miss = sum((1-u)**h for h in hits) / len(hits)
        upper = sum(comb(len(args), i) * (-u * prob)**i for i in range(3))
        for j in range(len(args) + 1):
            assert Fraction(sum(h <= j for h in hits), len(hits)) * (1-u)**j <= miss <= upper
    print(len(hits), "folded polynomials, exact thinning bounds")


def persist():
    # All monotone properties given by two triples on six points.
    ground = frozenset(range(6))
    triples = [frozenset(t) for t in combinations(ground, 3)]
    cases = 0
    for a, b in combinations(triples, 2):
        def win(x):
            return a <= x or b <= x

        for pool in triples:
            if win(pool):
                continue
            for v in {a - pool, b - pool}:
                if any(win(pool | (v - {x})) for x in v):
                    continue
                for size in range(7):
                    for selected in combinations(pool | v, size):
                        y = frozenset(selected)
                        if win(y):
                            assert v <= y
                            assert all(not win(y - {x}) for x in v)
                            cases += 1
    print(cases, "winning restrictions retaining every required position")


if __name__ == "__main__":
    fold()
    thin()
    persist()
