"""Exact mixed-weight and message checks on small paired words."""
from collections import Counter
from itertools import combinations
from math import comb

checks = Counter()


def choose(bits, k):
    return sum(1 << i for i in [i for i in range(bits.bit_length())
                                if bits >> i & 1][:k])


def test(r):
    u = (1 << r) - 1
    full = (1 << (2*r)) - 1
    words = [a | ((u ^ a) << r) for a in range(1 << r)]
    for a, x in enumerate(words):
        for b, y in enumerate(words):
            if b == a or b.bit_count() > a.bit_count():
                continue
            mixed = b | (x & ~u)
            assert mixed.bit_count() <= r
            lost = choose(a & ~b, 1)
            pair = lost | (lost << r)
            assert lost and not (mixed & pair)
            zeros = full ^ (x | y)
            t = zeros
            while True:
                for g in range(1, r - t.bit_count() - 1):
                    z = mixed | choose(full & ~(mixed | t | pair),
                                       r + g - mixed.bit_count())
                    assert z.bit_count() == r + g and z & (pair | t) == 0
                    assert (z | (z >> r)) & u != u
                    checks["padded"] += 1
                    checks["strict_deficit"] += (mixed.bit_count() < r)
                if not t:
                    break
                t = (t - 1) & zeros

    # Two adaptive counts. Equality of just the left contributions
    # need not imply a common path. Both sides always suffice.
    def run(x, row):
        messages = []
        for _ in range(2):
            value = x & row
            messages.append(((value & u).bit_count(), (value >> r).bit_count()))
            row = (row + 1 + 3 * value.bit_count()) & full
        return messages

    for row in range(1 << min(2*r, 7)):
        for x, y in combinations(words, 2):
            first, second = run(x, row), run(y, row)
            crossed = run((y & u) | (x & ~u), row)
            if first == second:
                assert first == crossed
                checks["adaptive"] += 1
            elif ([l for l, _ in first] == [l for l, _ in second] and
                  [l+h for l, h in first] != [l+h for l, h in crossed]):
                checks["left_only_miss"] += 1


for size in range(3, 8):
    test(size)
for v in range(256, 512):
    n = comb(v, 2)
    k = (v+1)//2
    for m in range(2, v//2 + 1):
        r = min(m//2, v//64)
        z = v-k-2*r
        assert min(k-2*r, z) >= m-2*r
        assert 3*(comb(k+2*r, 2)+r) <= n
        assert 3*(comb(k-2*r, 2)+z*(k-2)-m) >= 2*n
        checks["layout"] += 1
assert all(checks[k] for k in ("left_only_miss", "adaptive", "strict_deficit"))
print(dict(checks))
