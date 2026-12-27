"""Finite polynomial identities for (8) and (9) in affine.md."""

from itertools import combinations, product
from math import comb, prod


def raw_factor(role, word, x):
    # Three affine pairs per selector, evaluated at x.
    return prod((role + 1) * x + 3*i + 1 + ((word >> i) & 1) for i in range(3))


def coefficient(positions, pairs, a):
    # Sum the orbit columns by Hamming weight before expanding about one.
    columns = [0] * (len(positions) + 1)
    for pattern in product((0, 1), repeat=len(positions)):
        columns[sum(pattern)] += prod(pairs[i][b] for i, b in zip(positions, pattern))
    return sum(comb(w, a)*v for w, v in enumerate(columns) if w >= a)


def verify():
    pool = set(range(8))
    cases = 0
    vanished = 0
    # New common address inside the retained star, equal to a removed
    # address, or previously unused. Three fixed incident roles precede
    # the two other roles. Arbitrarily many of the free sums can vanish.
    for words in [(0, 1, 2, 3, 4), (1, 2, 3, 0, 4), (1, 2, 3, 4, 5)]:
        pins = words[:3]
        p, q = words[-2:]
        fixed = pins + (0, 0)
        free = pool - set(fixed)
        for k in range(6):
            for zeros in combinations(words, k):
                # After clearing (9), degree is at most (5+2)*3 + 8+2.
                # Check as polynomials by 32 exact integer evaluations.
                for x in range(-12, 20):
                    pairs = {i: (x + i + 1,
                                 -(x + i + 1) if i in zeros else 2*x + 5*i + 2)
                             for i in pool}
                    normal = {i: (pairs[i][1] if i in zeros else sum(pairs[i]))
                              for i in pool}
                    order = len(free.intersection(zeros))
                    combined = coefficient(free, pairs, order)
                    assert combined == prod(normal[i] for i in free)
                    # The additional pattern at 0 is available in both
                    # values exactly when it is outside the retained star.
                    if 0 not in pins:
                        combined *= normal[0]
                    old = [raw_factor(e, w, x) for e, w in enumerate(words)]
                    new = [raw_factor(e, w, x) for e, w in enumerate(fixed)]
                    for pattern in product((0, 1), repeat=5):
                        if sum(pattern[:3]) % 2 == 0:
                            continue
                        marked = [pairs[i][b] for i, b in zip(words, pattern)]
                        injection = prod(old) * prod(marked)
                        injection *= prod(sum(pairs[i]) for i in pool - set(words))
                        collision = prod(new) * prod(marked[:3]) * combined
                        numerator = prod(old[-2:]) * prod(marked[-2:])
                        denominator = prod(new[-2:]) * normal[p] * normal[q]
                        if denominator == 0:
                            vanished += 1
                        assert injection * denominator == collision * numerator
                        cases += 1
    assert cases == 3 * 32 * 32 * 16 and vanished
    print("cleared ratio evaluations", cases, "zero denominators at sample points", vanished)


if __name__ == "__main__":
    verify()
