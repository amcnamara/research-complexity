"""Finite controls for the positive-box argument. Standard library only."""
from itertools import combinations, product
from math import comb, isqrt
from collections import Counter


def formulas():
    # Truth tables on five bits. Keep smallest descriptions up to 9 leaves.
    n = 5
    words = list(range(1 << n))
    tables = [set() for _ in range(10)]
    for bit in range(n):
        tables[1].add(sum(1 << x for x in words if x >> bit & 1))
    seen = set(tables[1])
    pairs = 0
    for size in range(2, len(tables)):
        for a in range(1, size // 2 + 1):
            for left, right in product(tables[a], tables[size - a]):
                pairs += 1
                # overlapping variables allowed, including identical children
                tables[size].update({left & right, left | right} - seen)
        seen.update(tables[size])
    tight = 0
    for size, layer in enumerate(tables):
        for f in layer:
            one = min(x.bit_count() for x in words if f >> x & 1)
            zero = min(n - x.bit_count() for x in words if not (f >> x & 1))
            assert one * zero <= size and min(one, zero) <= isqrt(size)
            tight += one * zero == size
    # A socket needs a permission. Killing both bits gives a spurious zero.
    # For every row choice the same OR evaluates to one on the whole box.
    for row in [1, 2]:
        assert all(bool(row if not z else 3) for z in (0, 1))
    print("formula pairs, functions, tight products", pairs, len(seen), tight)


def descend(x):
    # A toy monotone integer, top represented by -1. Replacing a row by
    # top can only remove charges. In any fixed exterior, at most two row
    # values can tie. The exact bad set can depend on the previous row.
    charges = sum(a >= 2 for a in x)
    charges += sum(a >= 0 and b == a % 2 for a, b in zip(x, x[1:]))
    return 2 * len(x) - charges


def faces():
    m, q = 4, 7
    # -1 means free, 0 pins to the sampled row, 1 pins to top.
    info = {}
    for face in product((-1, 0, 1), repeat=m):
        free = [i for i, x in enumerate(face) if x < 0]
        tests = [sum(1 << i for i in u) for d in range(1, len(free) + 1)
                 for u in combinations(free, d)]
        info[face] = (free, tests, Counter())
    adaptive = strict = 0
    for rows in product(range(q), repeat=m):
        worst = 0
        for face, (free, tests, counts) in info.items():
            x = [r if z == 0 else -1 for r, z in zip(rows, face)]
            chain = [descend(x)]
            misses = 0
            for i in free:
                x[i] = rows[i]
                chain.append(descend(x))
                assert chain[-1] <= chain[-2]
                if chain[-2] == chain[-1]:
                    misses |= 1 << i
            assert len(set(chain)) == 1 + len(free) - misses.bit_count()
            for j in range(5):
                prefixes = {p >> (4 - j) for p in chain}
                assert len(set(chain)) <= len(prefixes) * (1 << (4 - j))
            for t in tests:
                counts[t] += (misses & t) == t
            worst = max(worst, misses.bit_count() - (m - len(free)))
        adaptive += worst == 0
        strict += min(rows) >= 2
    check = 0
    for _, tests, counts in info.values():
        for t in tests:
            d = t.bit_count()
            assert counts[t] * q**d <= q**m * 2**d
            check += 1
    assert adaptive >= strict > 0
    print("sample-face chains, joint tails, all faces pass, all strict",
          q**m * len(info), check, adaptive, strict)


def adaptive_formulas():
    # Repeated threshold leaves, including a second producer switched by
    # the actual complement of the first. The same wire recurs across terms.
    m = 6
    words = list(product(range(2), repeat=m))
    tests = paths = 0
    for order in ((0, 1, 2, 3, 4, 5), (2, 1, 0, 2, 3, 0)):
        for thresholds in product(range(1, 4), repeat=3):
            def bit(i, x):
                start = (0, 2, 3)[i]
                return int(sum(x[u] for u in order[start:start+3]) >= thresholds[i])

            def transcript(x):
                first = bit(0, x)
                second = bit(1, x) or ((1 - first) and bit(2, x))
                return first, second

            for masked in product((-1, 0, 1), repeat=m):
                domain = [x for x in words if all(b < 0 or x[i] == b
                                                  for i, b in enumerate(masked))]
                top = tuple(map(max, zip(*domain)))
                bottom = tuple(map(min, zip(*domain)))
                assert all(transcript(bottom) <= transcript(x) <= transcript(top)
                           for x in domain)
                # An explicit DNF of threshold t on three occurrences has
                # t*C(3,t) leaves. Once the first bit is fixed, second may
                # be the OR of two such descriptions.
                frozen = []
                for i in range(2):
                    used = [0] if i == 0 else ([1] if frozen[0] else [1, 2])
                    size = sum(thresholds[h]*comb(3, thresholds[h]) for h in used)
                    for cost in range(isqrt(size) + 1):
                        subset = None
                        for positions in combinations(range(m), cost):
                            for value in (0, 1):
                                xs = [x for x in domain if all(x[u] == value
                                                             for u in positions)]
                                if xs and len({transcript(x)[i] for x in xs}) == 1:
                                    subset = xs
                                    break
                            if subset:
                                break
                        if subset:
                            break
                    assert subset and cost <= isqrt(size)
                    domain = subset
                    frozen.append(transcript(domain[0])[i])
                    assert all(transcript(x)[:i+1] == tuple(frozen) for x in domain)
                    tests += 1
                paths += 1
    print("adaptive tests, paths", tests, paths)


if __name__ == "__main__":
    formulas()
    faces()
    adaptive_formulas()
