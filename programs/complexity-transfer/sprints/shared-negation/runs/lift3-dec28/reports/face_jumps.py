"""Finite checks on ternary faces only. No host or circuit search."""
from collections import Counter
from itertools import product
from math import comb


def volume(n, a):
    return sum(comb(n, i) for i in range(a + 1))


def check(n, j, d):
    # A face has open mask s and an orientation x with x & s = 0.
    # Choose one label at each face. Use a monotone rank that increases
    # on enough joins, with some oriented increases independent of labels.
    full = (1 << n) - 1
    masks = range(1 << n)
    points = [[x for x in masks if not x & s] for s in masks]
    label = {(s, x): (x + 3 * s + (x >> 1)) % j
             for s in masks for x in points[s]}
    score, best = {}, {}
    for s in masks:
        for x in points[s]:
            rank = int(x == 0)
            if s:
                rank = max(rank, max(score[s ^ i, x | v] for i in masks
                                     if i.bit_count() == 1 and s & i
                                     for v in (0, i)))
            # A tie with too many disagreements forces a strict increase.
            for a in masks:
                if (a | s) != s or a == s:
                    continue
                dif = s ^ a
                if dif.bit_count() <= d:
                    continue
                if any(score[a, x | v] == score[a, x | (dif ^ v)] == rank
                       and label[a, x | v] == label[a, x | (dif ^ v)]
                       for v in points[full ^ dif]):
                    rank += 1
                    break
            score[s, x] = rank
        best[s] = max(score[s, x] for x in points[s])

    trials, steps = 0, 0
    for s in masks:
        m = n - s.bit_count()
        size = 1 << m
        top = best[s]
        for w in range(1, m + 1):
            ball = [a for a in points[s] if a.bit_count() <= w]
            v, u = volume(m, w), volume(m, d)
            assert len(ball) == v
            # The join opens a random set independent of the first endpoint.
            law = Counter(a ^ b for a, b in product(ball, repeat=2))
            assert sum(law.values()) == v * v
            if all(best[s | a] == top for a in points[s] if a.bit_count() <= 2*w):
                for c in points[s]:
                    count = sum(score[s, c ^ a] == top for a in ball)
                    assert count <= j*u
            for q in range(top + 1):
                high = sum(score[s, x] >= q for x in points[s])
                good = 0
                for c in points[s]:
                    words = [c ^ a for a in ball if score[s, c ^ a] >= q]
                    for x, y in product(words, repeat=2):
                        dif = x ^ y
                        if label[s, x] == label[s, y] and dif.bit_count() > d:
                            assert score[s | dif, x & ~dif] > q
                            good += 1
                mass = sum(mult * (1 << a.bit_count()) *
                           sum(score[s | a, x] > q for x in points[s | a])
                           for a, mult in law.items())
                assert good <= mass
                assert j*size*good >= high**2 * v**2 - j*size*high*u*v
                trials += 1
                if high*v >= 2*j*size*u:
                    assert 2*j*size*mass >= high**2 * v**2
                    steps += 1
    return trials, steps


if __name__ == "__main__":
    cases = [check(n, j, d) for n in range(2, 6)
             for j in (1, 2, 3) for d in (0, 1)]
    print(len(cases), "rank tables,", sum(a for a, _ in cases),
          "threshold tests,", sum(b for _, b in cases), "density steps")
