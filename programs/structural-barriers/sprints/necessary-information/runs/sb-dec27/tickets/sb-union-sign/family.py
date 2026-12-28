"""Last-row union signs with the two tables each scaled by two.

Check the formula against sb-finite-counts/omit.py, retaining common
position labels throughout. Only the Python standard library is needed.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'sb-finite-counts'))
from omit import coefficient

# x = 1 and e = 2. Indices outside the plane start at bit two.
ROWS = {'A': ((1, 1), (2, 2, 2)),
        'B': ((1, 1), (2, 2, 3)),
        'C': ((1, 2, 3), (2, 2))}


def catalan(a):
    return comb(2*a, a)//(a+1)


def group(row, d, choices):
    """One union. -1 means singleton, otherwise the pair's label difference."""
    q = len(choices)
    n = choices.count(-1)
    a = q+3-d
    if a < 0 or 2*a > n:
        return 0
    p = q-n
    b = sum(x in (1, 3) for x in choices)
    c = sum(x in (2, 3) for x in choices)
    factor = {'A': 3*(2-b), 'B': 8-2*p+c-b, 'C': 2-b}[row]
    return factor * (1 << p) * comb(n, 2*a) * catalan(a)


@cache
def reference(row, d, choices):
    """The original, independent subset calculation, not the sign formula."""
    witness, fixed = ROWS[row]
    outside = tuple(x for i, v in enumerate(choices) for t in [4 << i]
                    for x in ((t,) if v == -1 else (t, t ^ v)))
    return coefficient(witness, fixed + outside, d, 1)


def family(row, d, slots):
    """Sum all choices in a family. Each slot lists every available position
    by its two low bits. Repeated entries are separate positions."""
    q = len(slots)
    a = q+3-d
    if a < 0 or 2*a > q:
        return 0
    cost = []
    for slot in slots:
        n = len(slot)
        assert n and all(0 <= x < 4 for x in slot)
        nx = sum(x & 1 for x in slot)
        ne = sum(x >> 1 for x in slot)
        beta = F(2*nx*(n-nx), n*n)
        gamma = F(2*ne*(n-ne), n*n)
        cost.append(beta if row != 'B' else 2*F(n-1, n)+beta-gamma)
    base = 8 if row == 'B' else 2
    total = F(0)
    for marked in combinations(range(q), 2*a):
        free = [i for i in range(q) if i not in marked]
        weight = prod(len(slots[i]) for i in marked)*prod(len(slots[i])**2 for i in free)
        total += weight * (base - sum(cost[i] for i in free))
    assert total.denominator == 1
    return (3 if row == 'A' else 1)*catalan(a)*int(total)


def replay(row, d, slots):
    """Aggregate by actually choosing singleton and distinct-position pairs.
    Equal label differences can share the old calculation by a basis change."""
    def options(slot):
        return [-1 for _ in slot] + [x ^ y for x, y in combinations(slot, 2)]
    hist = Counter(tuple(sorted(c)) for c in product(*(options(s) for s in slots)))
    actual = sum(count*reference(row, d, c) for c, count in hist.items())
    assert actual == family(row, d, slots), (row, d, slots, actual)
    expected = prod(len(s)*(len(s)+1)//2 for s in slots)
    assert sum(hist.values()) == expected
    print('family', row, 'd', d, 'sizes', [len(s) for s in slots],
          'unions', expected, 'sum', actual, flush=True)


if __name__ == '__main__':
    for q in (1, 2, 3, 4):
        total = 0
        for row in ROWS:
            for choices in combinations_with_replacement(range(-1, 4), q):
                for d in range(3, q+4):
                    actual = reference(row, d, choices)
                    assert actual == group(row, d, choices), (row, choices, d, actual)
                    total += 1
        print('one-union checks', q, total, flush=True)
    for q in (3, 4, 5, 6):
        replay('A', q+3, [(0, 1)]*q)
    replay('B', 7, [(0, 0, 1, 1)]*3 + [(0, 0, 0, 1, 1)])
    replay('C', 8, [(0, 1)]*5)
    for row in ROWS:
        replay(row, 6, [(0, 2), (0, 0, 1), (1, 3, 3), (1, 2)])
