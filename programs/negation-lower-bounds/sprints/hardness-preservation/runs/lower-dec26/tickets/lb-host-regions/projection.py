"""Finite checks of the observation and count certificate deductions in result.md."""
from itertools import combinations, product
from random import Random


def check_projections():
    # A toy slice. Keep w=1, v=2, r=3. An observation having two
    # outside bits can require at most one observed one.
    size = 10
    words = [x for x in range(1 << size) if x.bit_count() == 5]
    regions = [3 << i for i in range(0, size, 2)]

    def masks(h, width):
        free = [j for j in range(size) if not (h >> j) & 1]
        for length in range(width + 1):
            for bits in combinations(free, length):
                yield sum(1 << j for j in bits)

    pairs = [(h, m) for h in regions + [0] for m in masks(h, 2 if h else 3)]
    rng = Random(1203)
    comparisons = extra = restricted = 0
    for n in (7, 32, 65, 128, 200, 240):
        color = set(rng.sample(words, n))
        passed = set(words)
        for h, m in pairs:
            for t in {x & m for x in words}:
                if h and t.bit_count() > 1:
                    continue
                table = {x & h for x in color if x & m == t}
                passed = {x for x in passed if x & m != t or x & h in table}
        assert color <= passed
        for x in words:
            possible = True
            for h, m in pairs:
                if h and (x & m).bit_count() > 1:
                    restricted += 1
                    continue
                seen = any((x ^ y) & (m | h) == 0 for y in color)
                possible &= seen
                comparisons += 1
            assert possible == (x in passed)
        extra += len(passed - color)
    assert extra and restricted
    return comparisons, extra, restricted


def check_counts():
    cases = 0
    for s in range(13):
        for allow in product((0, 1), repeat=s + 1):
            for t in range(s + 1):
                if allow[t]:
                    continue
                a = b = t
                while a and not allow[a - 1]:
                    a -= 1
                while b < s and not allow[b + 1]:
                    b += 1
                certs = {(i, j) for i in range(t + 1) for j in range(s - t + 1)
                         if not any(allow[i:s - j + 1])}
                assert min(i + j for i, j in certs) == a + s - b
                limited = min((i + j for i, j in certs if i <= 1), default=s + 1)
                assert limited == (a + s - b if a <= 1 else s + 1)
                assert all(i >= a and j >= s - b for i, j in certs)
                cases += 1
    return cases


if __name__ == "__main__":
    print("agreements checked, extra words, omitted patterns", check_projections())
    print("false counts", check_counts())
