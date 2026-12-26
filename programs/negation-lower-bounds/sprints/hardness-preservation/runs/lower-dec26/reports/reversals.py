"""Finite checks of same-weight rank reversals and disjoint padding images."""
from functools import lru_cache
from itertools import combinations, product
from math import comb


@lru_cache(None)
def packing(yes, no):
    """Try skipping or pairing the first yes with each strictly higher no."""
    if not yes or not no:
        return 0
    best = packing(yes[1:], no)
    for j, z in enumerate(no):
        if yes[0] < z:
            best = max(best, 1 + packing(yes[1:], no[:j] + no[j + 1:]))
    return best


def reversals():
    # Histograms include unattained ranks, ties and empty classes.
    checked = 0
    for bins in product(range(3), repeat=8):
        yes, no = (tuple(i for i in range(4) for _ in range(k[i]))
                   for k in (bins[:4], bins[4:]))
        a = matched = pending = 0
        for i in range(4):
            for _ in range(no.count(i)):
                if pending:
                    pending -= 1
                    matched += 1
                else:
                    a = i
            pending += yes.count(i)
        errors = [sum(y < cut for y in yes) + sum(z > cut for z in no)
                  for cut in range(4)]
        assert packing(yes, no) == matched == min(errors) == errors[a]
        checked += 1
    return checked


def margins():
    checked = 0
    for v in range(256, 10001):
        k, n, cap = (v + 1) // 2, comb(v, 2), v // 64
        b = n // 64
        assert 3 * (comb(k + cap, 2) + cap + b) <= n
        assert 3 * (comb(k - cap, 2) + (v - k - cap) * (k - 2) - b) >= 2 * n
        for length in (8 * v**2, 8 * (v + 1)**2 - 1):
            b = length // 64
            assert 3 * (2 * n + b) <= length
            assert 3 * (length - 3 * n - b) >= 2 * length
            assert (length + 1) * (1 << (length // 128)) < 1 << b
        assert (n + 1) * (1 << (n // 128)) < 1 << (n // 64)
        checked += 1
    return checked


def images():
    # Examples with exactly three pairs, checking both extremes of the slack.
    # Each image contains every input on the requested source interval.
    count = 0
    tags = list(product((0, 1), repeat=3))
    for r in range(1, 6):
        base, b, free = 2, 3, 2 * 3 + r + 6
        central = range(base + b + r, base + free - b + 1)
        for d in range(1, r + 2):
            for chosen in combinations(central, d):
                for low in range(r + 2 - d):
                    offset = [w - base - b - low - i for i, w in enumerate(chosen)]
                    assert 0 <= offset[0] <= offset[-1] <= free - 2 * b
                    steps = [low + i for i in range(1, d)
                             for _ in range(offset[i] - offset[i - 1])]
                    assert len(steps) == offset[-1] - offset[0]
                    words = {}
                    for x in product((0, 1), repeat=r):
                        j = sum(x) - low
                        if not 0 <= j < d:
                            continue
                        pad = (1,) * offset[0] + tuple(int(sum(x) >= t) for t in steps)
                        pad += (0,) * (free - 2 * b - len(pad))
                        for tag in tags:
                            pairs = tuple(bit for bit0 in tag for bit in (bit0, 1 - bit0))
                            word = (1,) * base + x + pairs + pad
                            assert sum(word) == chosen[j] and word not in words
                            words[word] = tag
                            count += 1
                    # An adversary can hit all images with one word apiece.
                    hits = {tag: word for word, tag in words.items()}
                    assert len(hits) == 2**b
                    hits.pop(tags[0])
                    assert all(words[word] != tags[0] for word in hits.values())
    return count


if __name__ == "__main__":
    print("rank histograms", reversals())
    print("graph orders", margins())
    print("image words", images())
