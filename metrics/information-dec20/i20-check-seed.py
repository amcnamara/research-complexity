"""Exact finite controls for i20-check-seed. No independence across output
letters is imposed. All random coins below have integer sample counts.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

letters = range(4)
words = list(product(letters, repeat=2))
# Each mask coordinate has three equiprobable outcomes, two erasing.
masks = list(product(range(3), repeat=2))
q = F(2, 3)


def runs(x, seed, message):
    counts = Counter()
    for mask, coin in product(masks, range(3)):
        y = tuple(-1 if m else a for m, a in zip(mask, x))
        for_letter = [(message + seed + coin + y[1-i]) % 4 for i in range(2)]
        z = tuple(a if y[i] < 0 else (y[i]+1) % 4
                  for i, a in enumerate(for_letter))
        counts[y, z] += 1
    assert sum(counts.values()) == 27
    return counts


def erased(row, i):
    return [sum(w for (y, z), w in row.items() if y[i] < 0 and z[i] == a)
            for a in letters]


def paired(first, second, i):
    return sum(a*b for (y, z), a in first.items() for (t, u), b in second.items()
               if y[i] == t[i] == -1 and z[i] != u[i])


def randomized():
    tables = defaultdict(Counter)
    same = resampled = 0
    modes = mismatch = 0
    for x, c in product(words, range(2)):
        # Two possible messages with a 2:1 posterior given input and seed.
        encoder = Counter((sum(x) + c + int(coin == 2)) % 4 for coin in range(3))
        mixed = Counter()
        for j, weight in encoder.items():
            row = runs(x, c, j)
            for (y, z), count in row.items():
                tables[c, j, y][x, z] += weight * count
                mixed[y, z] += weight * count
            for i in range(2):
                p = [F(v, 18) for v in erased(row, i)]
                assert sum(p) == 1
                mismatch += p[x[i]] == max(p)
                modes += 1
                diff = paired(row, row, i)
                assert F(diff, 27**2) == q*q*(1-sum(v*v for v in p))
                same += 3 * weight * diff
        for i in range(2):
            resampled += paired(mixed, mixed, i)
    assert 0 < mismatch < modes and same < resampled
    total = 2 * 2 * len(words) * 81**2
    print("paired disagreement", F(same, total), "resampled", F(resampled, total))
    assert sum(sum(t.values()) for t in tables.values()) == 2*len(words)*81
    for tab in tables.values():
        norm = sum(tab.values())
        px, pz = Counter(), Counter()
        for (x, z), w in tab.items():
            px[x] += w
            pz[z] += w
        for x, z in product(px, pz):
            assert norm * tab[x, z] == px[x] * pz[z]
        for i in range(2):
            u = [sum(w for x, w in px.items() if x[i] == a) for a in letters]
            v = [sum(w for z, w in pz.items() if z[i] == a) for a in letters]
            collision = sum(a*b for a, b in zip(u, v))
            assert collision == norm * sum(w for (x, z), w in tab.items() if x[i] == z[i])
            assert sum(map(min, u, v))**2 <= 4 * collision
    print("decoder information records", len(tables), "invalid modes incl ties", mismatch, "/", modes)


def joint_test():
    # Single-site marginal example, separate from the ideal switch. Tune
    # probabilities so marginal accuracy is exact but joint accuracy fails.
    for x in letters:
        a, b, c = (i for i in letters if i != x)
        blank = {a: F(1, 2), b: F(1, 2), c: F(0)}
        reveal = {a: F(0), b: F(0), c: F(1)}
        assert all(q*blank[i] + (1-q)*reveal[i] == F(1, 3) for i in blank)
        joint_tv = sum(w*abs(prob-F(1, 3)) for w, law in
                       ((q, blank), (1-q, reveal)) for prob in law.values()) / 2
        assert joint_tv == F(4, 9)
    # With a uniform auxiliary, check the conditional density-ratio
    # distribution and its mean bit information on two sites.
    for x in words:
        rows = [z for z in words if all(a != b for a, b in zip(x, z))]
        mean = Counter()
        for u in rows:
            law = Counter()
            for mask, coins in product(masks, product(range(2), repeat=2)):
                z = tuple(u[i] if mask[i] else
                          [a for a in letters if a not in (x[i], u[i])][coins[i]]
                          for i in range(2))
                law[z] += 1
            assert sum(law.values()) == 36
            for z in rows:
                density_bits = sum(1 if a == b else -1 for a, b in zip(z, u))
                assert F(law[z], 4) == F(2)**density_bits
                mean[z] += law[z]
            assert sum(n * sum(1 if a == b else -1 for a, b in zip(z, u))
                       for z, n in law.items()) == 24
        assert set(mean.values()) == {36}
    print("marginal TV 0 vs independent joint TV 4/9, ideal channel entries", 16*9**2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions on")
    randomized()
    joint_test()
