"""Exact block placement and outside orders. The labels in an outside
constraint are distinct from the labels of the opposite type.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, factorial

from geometry import Square


def greedy(edges):
    used = set()
    result = []
    for u, v in edges:
        if u not in used and ~v not in used:
            used.update([u, ~v])
            result.append((u, v))
    assert all(i in used or ~j in used for i, j in edges)
    return result


@cache
def tails(req):
    vertices = sorted({v for e in req for v in e})
    ids = {v: 1 << i for i, v in enumerate(vertices)}
    before = [sum(ids[w] for w, z in req if z == v) for v in vertices]

    @cache
    def orders(mask):
        if not mask:
            return 1
        s = 0
        avail = mask
        while avail:
            b = avail & -avail
            if not before[b.bit_length()-1] & mask:
                s += orders(mask ^ b)
            avail -= b
        return s

    return F(orders((1 << len(vertices))-1), factorial(len(vertices)))


def examples(n):
    row = {(0, j): 1 for j in range(n)}
    yield "just row", row
    yield "two rows", row | {(1, j): 1 for j in range(n)}
    yield "same column", row | {(i, 0): 0 for i in range(1, n)}
    yield "sparse positives", row | {(i, i): 1 for i in range(1, n)}
    yield "sparse negatives", row | {(i, i): 0 for i in range(1, n)}
    yield "mixed", row | {(1, j): 1 for j in range(1, n)} | {(2, 0): 0, (3, 2): 1}
    yield "alternating", row | {(1, 0): 1, (2, 1): 1, (1, 1): 0, (2, 0): 0}


def audit(n, m):
    sq = Square(m)
    signed = [(a, (-1)**(m+1)*w) for a, w in enumerate(sq.atoms())
              if w and sq.winner(a)]
    assert sum(w for _, w in signed) == 1
    size = comb(n, m)**2
    p = F(m, n)
    for name, terms in examples(n):
        trials = [greedy(terms), greedy(reversed(terms))]
        by_set = [Counter(), Counter()]
        prob = response = F(0)
        for rows in combinations(range(n), m):
            for cols in combinations(range(n), m):
                masks = []
                for t, edges in enumerate(trials):
                    U = tuple(u for u, _ in edges if u in rows)
                    V = tuple(v for _, v in edges if v in cols)
                    by_set[t][U, V] += 1
                    masks.append(len(U)+len(V))
                plus = minus = 0
                order = []
                for (u, v), bit in terms.items():
                    if u in rows and v in cols:
                        b = 1 << (m*rows.index(u)+cols.index(v))
                        if bit:
                            plus |= b
                        else:
                            minus |= b
                    elif u in rows or v in cols:
                        if bit != int(u in rows):
                            break
                    else:
                        order.append((~v, u) if bit else (u, ~v))
                else:
                    assert sq.winner(plus)
                    val = sum(w for a, w in signed if a & plus == plus and not a & minus)
                    if val:
                        assert sq.has[plus | minus] and abs(val) <= 16**m
                        outside = tails(tuple(order))
                        for a, edges in zip(masks, trials):
                            r = sum(u not in rows and v not in cols for u, v in edges)
                            assert a >= m and r >= len(edges)-a
                            assert outside * 2**r <= 1
                        prob += outside / size
                        response += outside * abs(val) / size
        for t, edges in enumerate(trials):
            q = len(edges)
            for (U, V), count in by_set[t].items():
                assert F(count, size) <= p**(len(U)+len(V))
            estimate = sum(comb(2*q, a)*(2*p)**a for a in range(m, 2*q+1))/2**q
            assert prob <= estimate <= (5*p)**m
        assert response <= 16**m*prob
        if name == "alternating":
            assert not prob
        print(n, m, name, "nonzero", prob, "expected absolute", response)
    tails.cache_clear()


def amplified():
    # A full row followed by two rows required zero in columns 0,1,2.
    # Nonzero needs all three tested rows. All three columns must then
    # enter, by the crossing rule. The outside has no tests.
    n, m = 15, 3
    sq = Square(m)
    signed = [(a, w) for a, w in enumerate(sq.atoms()) if w and sq.winner(a)]
    hits = []
    for rows in combinations(range(n), m):
        for cols in combinations(range(n), m):
            if 0 not in rows or (set(rows) & {1, 2} and cols != (0, 1, 2)):
                continue
            mask = sum(sq.rows[i] for i, u in enumerate(rows) if u in (1, 2))
            d = sum(w for a, w in signed if a & 7 == 7 and not a & mask)
            if d:
                hits.append((rows, cols, d))
    assert hits == [((0, 1, 2), (0, 1, 2), -2)]
    print("amplified", F(len(hits), comb(n, m)**2),
          "expected absolute", F(sum(abs(t[-1]) for t in hits), comb(n, m)**2))


def endpoints(n, m):
    # Bound for every matching size, including slack when a > q.
    for q in range(n+1):
        lhs = sum(comb(2*q, a)*(2*m)**a*n**(2*q-a) for a in range(m, 2*q+1))
        assert lhs*n**m <= (5*m)**m * n**(2*q) * 2**q
    print("all q", n, m, "support", F(n, 5*m)**m, "mass", F(n, 80*m)**m)


if __name__ == "__main__":
    audit(5, 1)
    audit(10, 2)
    amplified()
    for n, m in [(5, 1), (10, 2), (25, 5), (160, 1), (320, 2), (513, 3)]:
        endpoints(n, m)
