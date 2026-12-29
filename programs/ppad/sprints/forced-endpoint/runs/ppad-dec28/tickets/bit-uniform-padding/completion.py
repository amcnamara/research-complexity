"""Exact partial-background diagnostics. Complements the asymptotic proof."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

from plant import W, binom, rows


def expected(k, a, b):
    """a, b are free output counts after setting other functions to zero."""
    p = [F(W(k)-W(k-i), 2*W(k)) for i in range(k+1)]
    return sum(binom(a, j, p[i])*binom(b, i, p[j])
               for i in range(b+1) for j in range(a+1))


def choices(rs, mask):
    """Leave a printed fixed zero record at every position marked 1."""
    for functions in product(*([tuple(0 for _ in next(iter(rs)))] if fixed
                               else list(rs) for fixed in mask)):
        weight = prod(rs[fn] for fixed, fn in zip(mask, functions) if not fixed)
        yield tuple(sum(y << i for i, y in enumerate(out)) for out in zip(*functions)), weight


def tail_count(k, mask, rs):
    s = list(choices(rs, mask[:k]))
    p = list(choices(rs, mask[k:]))
    total = good = tails = 0
    for a, w in s:
        for b, v in p:
            t = sum(b[y] == i for i, y in enumerate(a))
            assert a[0] == b[0] == 0 and t >= 1
            total += w*v
            tails += w*v*t
            good += w*v*(t == 1)
    assert total == (W(k)//2)**(2*k-sum(mask))
    assert F(tails, total) == expected(k, mask[:k].count(0), mask[k:].count(0))
    assert 0 < good <= total
    return F(good, total)


def by_words(k, mask, rs):
    """Evaluate the first moment by enumerating all pairs of vertices."""
    words = range(1 << k)
    law = {u: [F(sum(w for row, w in rs.items() if row[u] == bit), W(k)//2)
               for bit in [0, 1]] for u in words}

    def prob(z, y, fixed):
        return prod((F(bit == 0) if pin else law[z][bit])
                    for i, pin in enumerate(fixed) for bit in [(y >> i) & 1])

    total = sum(prob(u, v, mask[:k])*prob(v, u, mask[k:]) for u in words for v in words)
    assert total == expected(k, mask[:k].count(0), mask[k:].count(0))


if __name__ == "__main__":
    for k in range(1, 5):
        rs = Counter(r for r in rows(k) if r[0] == 0)
        assert sum(rs.values()) == W(k)//2
        rate = []
        for mask in product((0, 1), repeat=2*k):
            if k <= 2:
                rate.append(tail_count(k, mask, rs))
            by_words(k, mask, rs)
        print(f"k={k}, {4**k} masks verified",
              f"minimum valid fraction {min(rate)}" if rate else "")
    # The two layers need different sizes when their fixed output sets differ.
    assert expected(4, 4, 3) != expected(4, 3, 3)
    print("one pinned row vs both halves pinned", expected(4, 4, 3), expected(4, 3, 3))
