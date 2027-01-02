"""Exact, finite checks for the literal-cube calculations in collision.md."""
from collections import Counter
from itertools import combinations, product
from random import Random


def walsh(y):
    """Unnormalized coefficients in increasing binary mask order."""
    a = list(y)
    n = len(a)
    size = 1
    while size < n:
        for base in range(0, n, 2*size):
            for i in range(base, base+size):
                a[i], a[i+size] = a[i]+a[i+size], a[i]-a[i+size]
        size *= 2
    return a


def quadratic():
    # Two three-input products, times every quadratic sign. Walsh
    # expansion runs through every possible affine perturbation.
    n = 64
    pairs = [(1 << i)+(1 << j) for i, j in combinations(range(6), 2)]
    signs = [(-1)**((x & 7 == 7)+(x & 56 == 56)) for x in range(n)]
    peak = 0
    for code in range(1 << len(pairs)):
        if code:
            # Transition between successive binary-reflected Gray masks.
            mask = pairs[(code & -code).bit_length()-1]
            for x in range(n):
                if x & mask == mask:
                    signs[x] *= -1
        best = max(map(abs, walsh(signs)))
        peak = max(peak, best)
        assert 16*best**8 <= 9*n**8
    print("Quadratic signs modulo constants, largest numerator / 64",
          n*(1 << len(pairs)), peak)


def locality():
    # Each factor is a separate arbitrary truth table on the indicated
    # surviving controls. A maximal matching supplies the tested cover.
    rng = Random(1976)
    trials = 512
    for _ in range(trials):
        n = 7
        groups = [[i] for i in range(n)]
        for _ in range(rng.randrange(6)):
            groups.append(rng.sample(range(n), rng.randrange(2, 5)))
        gates = [(g, rng.getrandbits(1 << len(g))) for g in groups]
        cover = set()
        for g in groups:
            for i, j in combinations(g, 2):
                if i not in cover and j not in cover:
                    cover.update([i, j])
        assert all(len(set(g)-cover) <= 1 for g in groups)
        f = []
        for z in range(1 << n):
            bit = 0
            for g, table in gates:
                key = sum(((z >> i) & 1) << p for p, i in enumerate(g))
                bit ^= (table >> key) & 1
            f.append(1-2*bit)
        assert sum(c != 0 for c in walsh(f)) <= 4**len(cover)
    print("Local products", trials)


def halves():
    # Test a cube with the first segment fixed to all ones and the
    # remaining eight segments free. Every candidate below assigns
    # the first two terminals equal membership so its loss is positive.
    b = 8
    all_z = range(1 << b)
    masks = [1 << i for i in range(b)]
    masks += [0b10110111, 0b01010100, 3]

    def sign(z, a):
        return 1-2*((z & a).bit_count() % 2)

    def features(z):
        out = [1] + [sign(z, a) for a in masks]
        out.extend(1-2*int((z & a) == a) for a in (3, 12, 48, 192))
        return tuple(out)

    taps = [features(z) for z in all_z]
    k = len(taps[0])
    supports = [{j for j, c in enumerate(walsh(y)) if c} for y in zip(*taps)]
    total = {0}
    for _ in range(3):
        total |= {i ^ j for u in supports for i in total for j in u}
    freq = next(j for j in all_z if j not in total)
    pos, neg = [], []
    for z in all_z:
        bits = [(1, 1, 1)] + [((freq >> i) & 1, 1, (z >> i) & 1) for i in range(b)]
        parity = sum(a*c*d for a, c, d in bits) % 2
        assert parity == (1+((freq & z).bit_count())) % 2
        for i in masks:
            labels = [sign(z, i), sign(z, i)] + [sign(z, j ^ i) for j in range(b-1)]
            assert any((labels[j] != labels[(j+1) % len(bits)]) != bool(a*c*d)
                       for j, (a, c, d) in enumerate(bits))
        (pos if parity else neg).append(z)
    assert len(pos) == len(neg) == 1 << (b-1)
    comparisons = 0
    for cut in combinations(range(k), 3):
        def law(indices):
            return Counter(tuple(taps[j][i] for i in cut) for j in indices)
        assert law(pos) == law(neg)
        comparisons += 1
    print("Missing frequency, opposite lists, triple laws", freq, len(pos), comparisons)

    # Nonsymmetric transfer. For a forbidden column use its very
    # own integer coefficients in the common feature space.
    rng = Random(933)
    v = [[rng.randrange(-5, 6) for _ in range(k)] for _ in range(6)]
    u = [[sum(a*t for a, t in zip(row, z)) for row in v] for z in taps]
    for i in range(len(v)):
        assert sum(u[x][i]**2 for x in pos) == sum(u[y][i]**2 for y in neg)
    for y in neg:
        col = [rng.randrange(-4, 5) for _ in range(len(v))]
        a = [sum(row[i]*w for row, w in zip(v, col)) for i in range(k)]
        # Add a linear identity that is invisible on the required list.
        mult = y + 1
        a[0] += mult
        a[1] += mult
        a[2] += mult
        a[len(masks)] -= mult
        a[len(masks)+1] -= 2*mult
        err = [sum(c*t for c, t in zip(a, taps[z])) -
               sum(c*t for c, t in zip(col, u[z])) for z in all_z]
        assert sum(err[x]**2 for x in pos) == sum(err[x]**2 for x in neg) == 0
        assert err[y] == 0
        assert 2*sum(c*t for c, t in zip(col, u[y])) <= sum(t*t for t in u[y]+col)
    print("Nonsymmetric columns", len(neg))


if __name__ == "__main__":
    quadratic()
    locality()
    halves()
