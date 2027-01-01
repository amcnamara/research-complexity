"""Arithmetic tests for outer.md. No feasibility or optimization routine."""
from itertools import combinations, product


def prefixes(d):
    words = list(product((0, 1), repeat=d))
    pairs = 0
    for mask in range(1 << len(words)):
        bad = {w for i, w in enumerate(words) if mask >> i & 1}
        if not bad:
            continue
        cuts = set()
        for a in words:
            if a in bad:
                continue
            pairs += 1
            live = bad
            for i, bit in enumerate(a):
                after = {b for b in live if b[i] == bit}
                if not after:
                    b = min(live)
                    cuts.add((b, i))
                    assert a[:i] == b[:i] and bit != b[i]
                    break
                live = after
            else:
                raise AssertionError("missing first exit")
        assert len(cuts) <= d * len(bad)
        for b, i in cuts:
            assert all(c[:i] != b[:i] or c[i] == b[i] for c in bad)
    print("binary length", d, "good string / nonempty bad list pairs", pairs)


def control(r, scale):
    k = 3 * r
    labels = range(k)
    words = list(product((0, 1), repeat=k))
    masks = [w for w in words if sum(w) == r]
    sums = mixed = ties = losing = grids = 0
    # Prices and products scaled by 'scale'. For each singleton vector
    # the least admissible products give the largest reading on any sum.
    for a in product(range(scale + 1), repeat=k):
        if sum(a) != scale * r:
            continue
        grids += 1
        pairs = {(i, j): max(0, a[i] + a[j] - scale)
                 for i, j in combinations(labels, 2)}
        pure = all(i in (0, scale) for i in a)
        deficits = []
        for b in words:
            dist = sum(abs(i - scale * j) for i, j in zip(a, b))
            q = k * sum((2 * i - scale) * j for i, j in zip(a, b))
            assert k * r * scale - q == k * dist
            deficits.append(k * dist)
        for v in words:
            sing = sum(i * j for i, j in zip(a, v))
            pair = sum(c * v[i] * v[j] for (i, j), c in pairs.items())
            for s, t in product((0, 1), repeat=2):
                val = scale * (s * t - t) + (t - s) * sing - pair
                for offset in deficits:
                    assert val <= offset
                    sums += 1
                    if pure:
                        assert val <= 0
                        if val == offset:
                            ties += 1
                        else:
                            losing += 1
    for a, b in combinations(masks, 2):
        for j in range(1, 8):
            p = [j * x + (8 - j) * y for x, y in zip(a, b)]
            # Compare the actual support formula of the box to the
            # common feasible point at height kr, in eighths.
            assert sum(max(0, 2 * x - 8) for x in p) < 8 * r
            mixed += 1
    assert ties + losing == len(masks) * len(words) ** 2 * 4
    print("r", r, "grid rows", grids, "translated sums", sums,
          "pure ties", ties, "pure losses", losing, "strict mixtures", mixed)


if __name__ == "__main__":
    control(1, 6)
    control(2, 3)
    prefixes(4)
