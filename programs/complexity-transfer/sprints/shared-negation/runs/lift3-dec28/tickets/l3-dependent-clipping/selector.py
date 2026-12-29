"""Small deterministic checks of coarse and live comparisons. No host solver."""
from itertools import product


def route(cuts):
    n = len(cuts)
    height = (n - 1).bit_length()
    size = 1 << height
    flags = [True]
    word = amount = 0
    for depth in range(height):
        half = size >> (depth + 1)
        tests = cuts[half::2 * half]
        tests += [False] * (len(flags) - len(tests))
        upper = any(a and b for a, b in zip(flags, tests))
        lower = not upper
        word = word * 2 + int(upper)
        amount += len(flags) + len(flags) - 1 + 1 + 2 * len(flags)
        flags = [a and b for a in flags for b in (lower, upper)]
    assert amount == 4 * (size - 1)
    assert sum(flags) == 1 and flags[word]
    return word


def check_selector():
    count = 0
    for a, b in ((0, 0), (3, 7), (7, 4), (6, 16), (10, 8)):
        for d in range(1, 12):
            n = d * a + b + 1
            for r, t, live in product(range(a + 1), range(b + 1), (0, 1)):
                pairs = []
                cuts = [False] * n
                for i, j in product(range(a + 1), range(b + 1)):
                    coarse = (r >= i and t >= j)
                    fine = (2 * r + live >= 2 * i + 1 and t >= j)
                    cuts[d * i + d * (j // d)] |= coarse
                    cuts[d * i + j] |= fine
                    if fine:
                        pairs.append((i, j))
                for v in reversed(range(n - 1)):
                    cuts[v] |= cuts[v + 1]
                word = route(cuts)
                assert word == d * r + (t if live else t - t % d)
                assert cuts == [word >= k for k in range(n)]
                decoded = [(i, j) for i, j in pairs if d * i + j == word]
                assert decoded == ([(r, t)] if live else [])
                count += 1
    return count


def check_aux():
    total = 0
    for q in (1, 2, 4, 8, 16, 32):
        for p, j, m in product(range(q), (0, 1), (0, 1)):
            coord = q + 1 + p if j else q if m else p
            for k in range(2 * q + 2):
                cut = (j or m or p >= k) if k <= q else j and p >= k - q - 1
                assert bool(cut) == (coord >= k)
                total += 1
            assert (coord == q) == (m and not j)
            if coord != q:
                assert (coord if coord < q else coord - q - 1) == p
    return total


def check_product():
    # Abstract ordered paths with one exact step per successful late block.
    samples = 0
    for h in range(1, 65):
        for d in range(1, h + 1):
            for extra in (0, 1, h):
                levels = d * h + h + extra + 1
                failed = {d * h + d * ((j + extra) // d) for j in range(h + 1)}
                assert levels * len(failed) >= h * h
                assert len(failed) <= 2 + h // d
                for offset in (0, d - 1, h):
                    path = list(reversed(range(offset, offset + h + 1)))
                    suppressed = [v - v % d for v in path]
                    for threshold in (1, d, 2 * d):
                        good = [s for v, s in zip(path, suppressed) if v - s < threshold]
                        assert len(good) <= len(set(good)) * threshold
                        samples += 1
    return samples


if __name__ == "__main__":
    print("selections", check_selector(), "pin cuts", check_aux(), "path tests", check_product())
