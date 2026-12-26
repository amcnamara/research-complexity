"""Pointwise exhaustion for pricing.md. Inactive tests need not be monotone here."""

from itertools import product


def directions():
    covers = cuts = 0
    for n in range(1, 8):
        for w, f in product(range(n + 1), range(2)):
            # Clipping destroys any values chosen away from equality.
            reference = tuple(j < w or (j == w and f) for j in range(n + 1))
            for source in product(range(2), repeat=n + 1):
                if source[w] == f:
                    assert tuple(w >= j + 1 or (w >= j and bit)
                                 for j, bit in enumerate(source)) == reference
            for code in product(range(2), repeat=n + 1):
                names = [i for i, bit in enumerate(code) if bit]
                valid = any(j <= w for j in names) if f else all(j >= w for j in names)
                value = any(reference[j] for j in names)
                assert (value == f) == valid
                covers += 1
                if valid:
                    # Below, at, and above a rank. i is the cut, R the input rank.
                    for i, R in ((1, 0), (1, 1), (1, 2)):
                        odd = [2 * R + z >= 2 * i + 1 for z in code]
                        read = R > i or any(h and d for h, d in zip(odd, reference))
                        assert read == (2 * R + f >= 2 * i + 1)
                        cuts += 1
    return covers, cuts


def depths(n):
    rank = [0] * (n + 1)

    def split(low, high, d):
        if low <= high:
            j = (low + high) // 2
            rank[j] = d
            split(low, j - 1, d + 1)
            split(j + 1, high, d + 1)

    split(0, n, 0)
    assert max(rank) + 1 == (n + 1).bit_length()
    return rank


def decode(a, b, ds, p, f, winner, r, levels):
    u = [all(bit for bit, depth in zip(a, ds) if depth <= d) for d in range(p)]
    v = [any(bit for bit, depth in zip(b, ds) if depth <= d) for d in range(p)]
    e = ds[winner]
    assert (v == [d >= e for d in range(p)] if f else u == [d < e for d in range(p)])
    score = [2 * r + f >= j for j in range(1, 2 * levels)]
    entries = score + u + v
    R = sum(entries)
    # Recover signs using the other entries only, on the selected rank.
    inverse = [sum(entries[:i] + entries[i+1:]) >= R for i in range(len(entries))]
    assert all(x != y for x, y in zip(entries, inverse))
    signs = [any(hi and lo for hi, lo in zip(([True] + score)[parity::2],
                                              (inverse[:len(score)] + [True])[parity::2]))
             for parity in (0, 1)]
    assert signs == [not f, bool(f)]
    nu, nv = inverse[len(score):len(score)+p], inverse[-p:]
    no = [signs[0] and (d == 0 or u[d-1]) and nu[d] for d in range(p)]
    yes = [signs[1] and (d == 0 or nv[d-1]) and v[d] for d in range(p)]
    for j, d in enumerate(ds):
        same = all(a[k] for k, z in enumerate(ds) if k != j and z == d)
        picked = (no[d] and same) or (yes[d] and b[j])
        assert picked == (j == winner)
    return 1


def clipped():
    count = 0
    for n in range(1, 6):
        ds = depths(n)
        p = max(ds) + 1
        strings = list(product(range(2), repeat=n + 1))
        for low in range(n + 1):
            for high in range(low, n + 1):
                feasible = range(low, high + 1)
                winner = min(feasible, key=ds.__getitem__)
                assert sum(ds[j] == ds[winner] for j in feasible) == 1
                for f in range(2):
                    for active in strings:
                        if any(active[j] != (f if j in feasible else 1 - f)
                               for j, d in enumerate(ds) if d <= ds[winner]):
                            continue
                        for other in strings:
                            a, b = (other, active) if f else (active, other)
                            for r, levels in ((0, 1), (0, 3), (1, 3), (2, 3)):
                                count += decode(a, b, ds, p, f, winner, r, levels)
    return count


if __name__ == "__main__":
    print("directional covers, odd cuts:", directions())
    print("clipped joint decodings:", clipped())
