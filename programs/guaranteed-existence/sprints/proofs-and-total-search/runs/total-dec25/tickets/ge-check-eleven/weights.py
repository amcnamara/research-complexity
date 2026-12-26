"""Exact signed kernels and binary weights on small instances of block I."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, prod

from subsets import cols, decoded, pairs, rows, words


def fall(a, n):
    return prod(a - i for i in range(n))


def layer(mask):
    """Lagrange interpolation of the true rank at 5/2, over four flags."""
    c = Q(5, 2)
    n = sum(mask)
    return prod((c - j)/(n - j) for j in range(5) if j != n) / comb(4, n)


def kernel(left, right, h, probes):
    """Condition on true flags. Mix matching sizes 0..3 with signed weights."""
    a, b = len(left), len(right)
    factorial_means = [Q(fall(a, s)*fall(b, s))/fall(h, s) for s in range(min(3, a, b)+1)]
    mass = Counter()
    tested = 0
    for t in range(len(factorial_means)):
        # Translate the generating polynomial from powers of (x-1) to x.
        weight = sum((-1)**(s-t)*comb(s, t)*factorial_means[s]/factorial(s)
                     for s in range(t, len(factorial_means)))
        size = comb(a, t)*fall(b, t)
        seen = Counter()
        for ls, rs in product(combinations(left, t), permutations(right, t)):
            matching = set(zip(ls, rs))
            tested += 1
            for i, event in enumerate(probes):
                if not all(matching & part for part in event):
                    continue
                seen[i, None] += 1
                for site in set(left) - set(ls):
                    seen[i, (0, site)] += 1
                for site in set(right) - set(rs):
                    seen[i, (1, site)] += 1
        for key, count in seen.items():
            mass[key] += count*weight/size
    assert mass[0, None] == 1
    return mass, tested


def signed():
    # N=2, two links. In link zero, columns 0 and 4 share a flag,
    # which is row 2 in link one. Test a prefix spanning both copies.
    first = [[], [{(0, 0)}], [{(0, 0)}, {(1, 4)}], [{(0, j) for j in range(5)}]]
    last = [[], [{(2, 0)}], [{(1, 0), (1, 1)}]]
    joint = Counter()
    most = most_gap = tests = 0
    for flags in product((0, 1), repeat=4):
        active = [i for i, bit in enumerate(flags) if bit]
        left0, right0 = list(range(5)), active + [i+4 for i in active]
        left1, right1 = [0, 1] + [i+2 for i in active], list(range(4))
        u, size0 = kernel(left0, right0, Q(5), first)
        v, size1 = kernel(left1, right1, Q(9, 2), last)
        tests += size0 + size1
        for i, j, mark in product(range(len(first)), range(len(last)), (0, 1)):
            weight = layer(flags)*(flags[0] if mark else 1)
            z = weight*u[i, None]*v[j, None]
            joint[i, j, mark, None] += z
            for site in left1:
                joint[i, j, mark, ("active", site)] += z
            for (p, site), value in u.items():
                if p == i and site is not None:
                    joint[i, j, mark, (0, *site)] += weight*value*v[j, None]
            for (p, site), value in v.items():
                if p == j and site is not None:
                    joint[i, j, mark, (1, *site)] += weight*u[i, None]*value
    assert joint[0, 0, 0, None] == 1
    # Forced three times across the two links, counted just once.
    assert joint[2, 1, 0, None] == joint[2, 1, 1, None] == Q(5, 8)/20/Q(9, 2)
    checked = 0
    for i, j, mark in product(range(len(first)), range(len(last)), (0, 1)):
        event = (i, j, mark)
        total = joint[event + (None,)]
        assert 0 <= total <= 1
        most = max(most, total)
        for link, side, width in [(0, 0, 5), (0, 1, 8), (1, 0, 6), (1, 1, 4)]:
            for site in range(width):
                observed = joint[event + ((link, side, site),)]
                expected = Q(0)
                if (link, side) == (1, 0) and site != (None, 2, 1)[j]:
                    active = joint[event + (("active", site),)]
                    expected = active * Q(1, 2)/(Q(9, 2) - len(last[j]))
                assert observed == expected and 0 <= observed <= total/2
                most_gap = max(most_gap, observed)
                checked += 1
    print("matching atoms", tests, "residuals", checked, "maximum moment", most,
          "maximum defect", most_gap)


def toy_gates():
    # Keep all gates of N=2, two layers of graphs. Stress the integer
    # identity by recycling just four physical evaluations. Constants
    # use codes 4 and 5. The lower bound never uses this recycling.
    for stage, (left, right) in enumerate([([5]*5, [3]*8), ([5]*2 + [3]*4, [5]*4)]):
        edges = [[2 + ((i+j) % 3 == 0) for j in range(len(right))] for i in range(len(left))]
        for orientation, ends, lines in [(1, left, edges), (-1, right, zip(*edges))]:
            for site, (end, line) in enumerate(zip(ends, lines, strict=True)):
                old = 4
                for j, edge in enumerate(line):
                    new = end if j + 1 == len(line) else (site + j) % 2
                    yield (old, edge, new), orientation * (1 << stage)
                    old = new


def rectangles():
    matrix = [[decoded(x, *y) for y in pairs] for x in words]
    partials = [[Counter() for _ in cols] for _ in rows]
    mult = Counter()
    for gate, scale in toy_gates():
        points = sorted({i for i in gate if i < 4})
        fibers = defaultdict(list)
        for x in rows:
            fibers[tuple(words[x][i] for i in points)].append(x)
        for address, aa in fibers.items():
            columns = defaultdict(list)
            padded = [0]*4
            for i, value in zip(points, address):
                padded[i] = value
            for y in cols:
                word = decoded(padded, *pairs[y]) | (1 << 5)
                columns[tuple((word >> i) & 1 for i in gate)].append(y)
            for (u, e, v), bb in columns.items():
                g = v - e - u
                if g == 0:
                    continue
                mult[g, scale] += 1
                for x, y in product(aa, bb):
                    word = matrix[x][y] | (1 << 5)
                    assert tuple((word >> i) & 1 for i in gate) == (u, e, v)
                    partials[x][y][scale*g] += 1
    assert {g for g, _ in mult} == {-2, -1, 1}
    assert max(abs(g*s) for g, s in mult) == 4
    for row in partials:
        for counts in row:
            assert sum(w*n for w, n in counts.items()) == 1
            for modulus in (2, 3, 5, 7):
                assert sum((w % modulus)*n for w, n in counts.items()) % modulus == 1
    print("rectangles", sum(mult.values()), "pairs", len(rows)*len(cols),
          "terms vanishing mod two", sum(n for (g, s), n in mult.items() if g*s % 2 == 0))


if __name__ == "__main__":
    signed()
    rectangles()
