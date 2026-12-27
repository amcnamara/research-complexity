"""Finite consistency checks for the simultaneous reader arguments. No dependencies."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def activation():
    # Uniform even parity on u bits is (u-1)-wise independent.
    # Pairing with independent labels splits pattern probabilities equally.
    # Compare probabilities by the two consecutive inclusion-exclusion bounds.
    trials = 0
    for u in range(2, 10):
        l = u - 1
        words = [z for z in range(1 << u) if not z.bit_count() % 2]
        for j in range(l):
            for selected in combinations(range(u), j):
                mask = sum(1 << i for i in selected)
                for num in range(l - j + 1):
                    term = sum(comb((z ^ mask).bit_count(), num)
                               for z in words if z & mask == mask)
                    assert F(term, len(words)) == F(comb(u - j, num), 2**(j + num))
                bounds = [sum((-1)**a * F(comb(u-j, a), 2**(j+a))
                              for a in range(end+1))
                          for end in (l-j-1, l-j)]
                actual = F(int(mask in words), len(words))
                assert min(bounds) <= actual <= max(bounds)
                assert min(bounds) <= F(1, 2**u) <= max(bounds)
                trials += 1
    print("activation patterns", trials)


def residuals():
    total = 0
    for k in range(1, 5):
        for truth in range(1 << (1 << k)):
            bits = [(truth >> i) & 1 for i in range(1 << k)]
            additive = 0
            for i in range(k):
                step = 1 << i
                collides = [z for z in range(1 << k)
                            if not z & step and bits[z] == bits[z | step]]
                if not collides:
                    additive |= step
                else:
                    # At every baseline a witness can be chosen without
                    # consulting the toggled bit itself.
                    for b in range(1 << k):
                        toggles = (b & ~step) ^ collides[0]
                        assert bits[b ^ toggles] == bits[b ^ toggles ^ step]
            for b, out in enumerate(bits):
                assert out == (bits[b & ~additive] ^ ((b & additive).bit_count() % 2))
            total += 1
    print("Boolean tables", total)


def walk():
    # Unequal degrees, two color roles, remote repeats, and adjacent reversals.
    sides = (range(3), range(3, 7))
    edges = [(i, j) for i, j in product(*sides) if (i, j) not in ((0, 3), (2, 6))]
    nbr = {i: {} for i in range(7)}
    for a, b in edges:
        nbr[a][b] = nbr[b][a] = (a, (a + b) % 3)
    order = 6
    seen = Counter()
    total = 0

    def extend(path, labels, wt):
        nonlocal total
        v = path[-1]
        if len(labels) < order:
            for y, c in nbr[v].items():
                extend(path + [y], labels + [c], wt / len(nbr[v]))
            return
        if v != path[0]:
            return
        total += 1
        seen["all"] += wt
        if path[0] == path[2]:
            seen["return"] += wt
        for i, c in enumerate(labels):
            if c[1] == path[0] % 3:
                seen["list", i] += wt
            if i > 0:
                for h in range(2):
                    if c[h] == labels[0][h]:
                        seen["pair", h, i] += wt

    for i in nbr:
        extend([i], [], F(1))

    def matrix(test):
        return [[F(int(j in nbr[i] and test(i, j)), len(nbr[i]))
                 for j in nbr] for i in nbr]

    def mul(a, b):
        return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]

    p = matrix(lambda i, j: True)
    ident = [[F(i == j) for j in nbr] for i in nbr]
    powers = [ident]
    for _ in range(order):
        powers.append(mul(powers[-1], p))

    def tr(a):
        return sum(a[i][i] for i in nbr)

    assert tr(powers[order]) == seen["all"]
    assert sum(powers[2][i][i]*powers[order-2][i][i] for i in nbr) == seen["return"]
    for h in range(2):
        mats = [matrix(lambda i, j: nbr[i][j][h] == c) for c in range(3)]
        for i in range(1, order):
            value = sum(tr(mul(mul(pc, powers[i-1]), mul(pc, powers[order-i-1])))
                        for pc in mats)
            assert value == seen["pair", h, i]
        limit = max(sum(nbr[i][j][h] == c for i, j in edges) for c in range(3))
        d = min(map(len, nbr.values()))
        sq = [mul(mul(pc, powers[2]), pc) for pc in mats]
        for i in nbr:
            assert sum(sum(a[i]) for a in sq) <= F(2*limit, d*d)
    for i in range(order):
        value = sum(mul(mul(powers[i], pc), powers[order-i-1])[x][x]
                    for c, pc in enumerate(mats) for x in nbr if x % 3 == c)
        assert value == seen["list", i]
    assert seen["list", 3] > 0
    print("rooted closed walks", total, "total weight", seen["all"])


def residue():
    # All maps of a binary plane to six edge bits on K_2,3, including translations.
    # Group directions by their coefficient vector. At a vertex the signed
    # multiplicities mod three must vanish for each nonzero vector separately.
    edges = list(product(range(2), range(2, 5)))
    stars = [[j for j, e in enumerate(edges) if i in e] for i in range(5)]
    values = [tuple(sum((x >> j) & 1 for j in s) % 3 for s in stars)
              for x in range(1 << len(edges))]
    total = flat = 0
    for cols in product(range(4), repeat=len(edges)):
        flips = [sum(((c & t).bit_count() % 2) << i for i, c in enumerate(cols))
                 for t in range(4)]
        for x in range(1 << len(edges)):
            preserves = all(values[x ^ v] == values[x] for v in flips)
            criterion = all(sum(1 - 2*((x >> j) & 1) for j in s if cols[j] == c)
                            % 3 == 0 for s in stars for c in (1, 2, 3))
            assert criterion == preserves
            if preserves:
                assert len(set(flips)) <= 2  # rank <= 6 / girth, girth = 4
                flat += 1
            total += 1
    print("affine maps", total, "preserving all residues", flat)


def zero_sums():
    # Test the remainder count on deterministic sequences in a mixed group.
    for n in range(2, 24):
        counts = Counter({0: 1})
        for i in range(n):
            shift = (i*i + n*i + 1) % 6
            counts += Counter({(z + shift) % 6: a for z, a in counts.items()})
        assert counts[0] * sum(comb(n, i) for i in range(min(n, 5)+1)) >= 1 << n
    print("cyclic zero-sum counts", 22)


if __name__ == "__main__":
    activation()
    residuals()
    walk()
    residue()
    zero_sums()
