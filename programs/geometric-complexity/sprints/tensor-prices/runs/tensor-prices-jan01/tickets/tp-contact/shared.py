"""Exact controls for the four-mask restriction and the shared cover."""

from fractions import Fraction as F
from itertools import combinations, permutations, product

from checks import loss


ROWS = range(4)
MASKS = tuple(3 | 1 << (2 + i) for i in ROWS)
PAIRS = tuple(combinations(ROWS, 2))
WORDS = (None, *ROWS)


def column(L, p, w, a, b, h, j):
    """Oriented atom (a,b), word h (None is the zero word), vertex j."""
    if h is None:
        return 0 if j in (a, b) else L / (2*w*(1+p))
    if h == j:
        if j in (a, b):
            return 1 / (6*w*(1 if j == a else p))
        return (L - (p + 1/p)/6) / (2*w*(1+p))
    if j in (a, b):
        return 0
    if h == a:
        return L+1
    if h == b:
        return L
    return 2*L*p*p/(1+p)


def exact(L):
    p = L/(1+L)
    w = 1/(2*(1+p*p))
    bound = max(3, 2*(1+p*p))
    targets = {(i, h, j): L*(i != j) + (i == h)
               for i, h, j in product(ROWS, WORDS, ROWS)}
    if bound == 3:
        # A row atom for each row, each with weight one.
        atoms = [(F(1), [int(i == a) for i in ROWS],
                  {(h, j): targets[a, h, j] for h, j in product(WORDS, ROWS)})
                 for a in ROWS]
    else:
        atoms = [(w, [int(i == a) + p*(i == b) for i in ROWS],
                  {(h, j): column(L, p, w, a, b, h, j)
                   for h, j in product(WORDS, ROWS)})
                 for a, b in permutations(ROWS, 2)]
    assert sum(t[0] for t in atoms) == F(12)/bound > 3
    totals = dict.fromkeys(targets, F(0))
    for weight, row, col in atoms:
        mass = F(0)
        for (i, h, j), z in targets.items():
            v = row[i] * col[h, j]
            assert 0 <= v <= z
            totals[i, h, j] += weight*v
            if i == h and i != j:
                mass += v/z
        assert mass == bound
    assert totals == targets
    return len(atoms)*len(targets)


def all_words():
    # For r=3, the unused bits outside the two modes and 9 labels do not matter.
    for h in ROWS:
        assert [loss(a, (0, 0, 1 | 1 << (2+h))) for a in MASKS] == [
            int(h == i) for i in ROWS]
    L = F(4096)
    e = 6/L
    assert 0 < e < F(1, 2)
    tested = over = under = 0
    for word in product(range(2), range(2), range(1 << 9)):
        m = [loss(a, word) for a in MASKS]
        for i, j in product(ROWS, repeat=2):
            t = L*(i != j)
            combined = F(0)
            for pair in PAIRS:
                deficit = L*int(i in pair and j not in pair)
                v = F(2, 3)*m[j]*int(i in pair and j in pair)
                assert 0 <= deficit <= t
                assert 0 <= v <= m[i]+e*t
                z = v+(1-e)*deficit
                assert 0 <= z <= m[i]+t
                combined += z/2
            W = combined-(1-e)*t
            if i == j:
                assert W == m[i]
            over += W > m[i]
            under += W < m[i]
            gap = m[i]+t-combined
            assert 0 <= gap <= 2*e*(m[i]+t)
            tested += 1
    return tested, over, under


if __name__ == "__main__":
    dilations = sorted({F(a, b) for b in range(1, 10) for a in range(b, 50)}
                       | {F(10**60), F(169, 70), F(408, 169)})
    print("scales, atom entries", len(dilations), sum(exact(L) for L in dilations))
    print("all words, high, low", *all_words())
