"""Controls for the single-cut selector and padding. Uses published exact cube tools."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

from diagonal import EMPTY, cube, expand, marginal, multiply
from rounding import clean


def edges(i, t, length, change):
    # x_0=1, x_length=0. Either represent x_{t-1} - x_t by its
    # changes or write its nonconstant pieces as one literal each.
    if change:
        for a, b in ((1, 0), (0, 1)):
            if (t == 1 and not a) or (t == length and b):
                continue
            yield frozenset(((i, j), v) for j, v in ((t-1, a), (t, b))
                            if 0 < j < length), a-b
    else:
        yield (frozenset({((i, t-1), 1)}) if t > 1 else EMPTY), 1
        if t < length:
            yield frozenset({((i, t), 1)}), -1


def terms(h, n):
    m = h-1
    length = m*n
    for slots in product(range(1, length+1), repeat=h):
        i, j = next((u, v) for u, v in combinations(range(h), 2)
                    if slots[u] % m == slots[v] % m)
        for choices in product(*(edges(z, t, length, z in (i, j))
                                 for z, t in enumerate(slots))):
            source = choices[i][0] | choices[j][0]
            u = EMPTY
            sign = 1
            for block, c in choices:
                u |= block
                sign *= c
            assert source <= u and 2 <= len(source) <= 4
            assert len(u) - len(source) <= h-2
            yield u, sign, source


def check_proof(h, n, k):
    raw = Counter()
    padded = Counter()
    first = {}
    for u, c, source in terms(h, n):
        raw[u] += c
        first.setdefault(u, source)
    raw = {u: c for u, c in raw.items() if c}
    assert expand(raw.items()) == {EMPTY: 1}
    for u, c in raw.items():
        s = first[u]
        for word in product(range(2), repeat=k-len(s)):
            extra = cube([("pad", i) for i in range(len(word))], word)
            assert len(s | extra) == k
            padded[u | extra] += c
    assert expand(padded.items()) == {EMPTY: 1}
    assert max(map(len, padded)) <= k+h-2
    assert len(padded) * 2**(h-2) >= n**h
    # Restriction to zeros on the common pool.
    recovered = clean((frozenset((key, b) for key, b in u if key[0] != "pad"), c)
                      for u, c in padded.items()
                      if all(not b for key, b in u if key[0] == "pad"))
    assert recovered == raw
    delta = F(1, 2**17)
    tail = [(cube(("a", "b"), u), delta) for u in ((0, 1), (1, 0))] + [(EMPTY, -delta)]
    repair = clean(multiply(tail, list(padded.items())))
    assert expand(repair.items()) == expand(tail)
    assert max(map(len, repair)) <= k+h
    print("h, n, k, raw terms, padded terms, repair width",
          h, n, k, len(raw), len(padded), max(map(len, repair)))


def intervals(h, n):
    m = h-1
    length = n*m
    count = 0
    for word in product((0, 1, None), repeat=length-1):
        lo = 1 + max([0] + [i for i, b in enumerate(word, 1) if b == 1])
        hi = min([length] + [i for i, b in enumerate(word, 1) if b == 0])
        slots = {t for t in range(1, length+1)
                 if all(b is None or b == (j < t) for j, b in enumerate(word, 1))}
        assert slots == set(range(lo, hi+1))
        sensitive = [i for i in range(n)
                     if 0 < len(slots.intersection(range(i*m+1, i*m+m+1))) < m]
        assert len(sensitive) <= 2
        count += 1
    print("cut cylinders", h, n, count)


def collisions(h, n):
    # The first two cuts are pinned. Enumerate every interval for every
    # other cut, with all independent label draws and all common holes.
    law = marginal(h)
    length = n*(h-1)
    ranges = [(lo, hi) for lo in range(1, length+1) for hi in range(lo, length+1)]
    count, peak = 0, 0
    for same in range(1, h):
        tail = {a[2:]: w for a, w in law.items() if a[:2] == (same, same)}
        for boxes in product(ranges, repeat=h-2):
            hits = 0
            for labels in product(range(n), repeat=h-2):
                result = sum(w for holes, w in tail.items()
                             if all(lo <= v*(h-1)+k <= hi
                                    for (lo, hi), v, k in zip(boxes, labels, holes)))
                hits += result != 0
            assert hits <= 2**(h-2)
            peak = max(peak, hits)
            count += 1
    assert peak == 2**(h-2)
    print("collision tests, peak probability", count, F(peak, n**h))


def sizes():
    for k in range(8, 65):
        n = 2**k
        b = 256*k*k
        q = b//32
        for h in range(3, k+1):
            assert q >= 3*k*h
            assert b*b//2 - h > k*h
            assert (5*b*(2*n*(h-1))**h * 2**(2*k+h)).bit_length() < b


if __name__ == "__main__":
    check_proof(3, 3, 5)
    check_proof(4, 2, 4)
    intervals(3, 4)
    intervals(4, 3)
    intervals(5, 3)
    collisions(3, 4)
    collisions(4, 3)
    sizes()
