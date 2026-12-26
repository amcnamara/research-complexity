"""Exact controls on the two estimates for a single deletion mask."""

from itertools import combinations, product
from math import comb


def avoidance():
    m, k, c = 7, 6, 4
    words = [tuple(sum(a * x**j for j, a in enumerate(coeff)) % m
                   for x in range(1, k + 1))
             for coeff in product(range(m), repeat=c)]
    eligible = sum(2 * len(set(w)) >= k for w in words)
    checked = 0
    for bits in range(1 << m):
        size = bits.bit_count()
        counts = [0] * (k + 1)
        good = 0
        for w in words:
            hits = sum((bits >> x) & 1 for x in w)
            counts[hits] += 1
            if hits == 0 and 2 * len(set(w)) >= k:
                good += 1
        partial = 0
        for j in range(c + 1):
            moment = sum(counts[i] * comb(i, j) for i in range(k + 1))
            assert moment == comb(k, j) * size**j * m**(c - j)
            partial += (-1)**j * moment
            if j % 2 == 0:
                assert good <= counts[0] <= partial
                # Compare to independent avoidance plus the next term.
                assert partial * m**(k - c) <= (
                    (m - size)**k + comb(k, j + 1) * size**(j + 1) * m**(k - j - 1)
                )
                checked += 1
    print(eligible, "eligible words out of", len(words), "and", checked, "upper bounds")


def padding():
    checked = 0
    for m in range(3, 11):
        for s in range(1, m):
            for w in range(m - s + 1):
                for t in range(s, m + 1):
                    # Witness first, mask next. Vary the extra t-s labels.
                    hits = [sum(x < s + w for x in extra)
                            for extra in combinations(range(s, m), t - s)]
                    for j in range(w + 1):
                        lhs = sum(comb(x, j) for x in hits)
                        if j <= t - s:
                            assert lhs == comb(w, j) * comb(m - s - j, t - s - j)
                        else:
                            assert not lhs
                        assert lhs * m**j <= len(hits) * comb(w, j) * t**j
                        checked += 1
    print(checked, "padding moments")


if __name__ == "__main__":
    avoidance()
    padding()
