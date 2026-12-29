"""Finite certificates for bit-linear-bank. Run with assertions enabled."""

from itertools import combinations, product
from random import Random


def rank(rows, p):
    """Prime-field elimination for p in {2,3}."""
    pivots = {}
    for row in rows:
        w = [v % p for v in row]
        for i in range(len(w)):
            x = w[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [x * v % p for v in w]
                break
            w = [(a - x*b) % p for a, b in zip(w, pivots[i])]
    return len(pivots)


# Four elements as binary coefficients of 1, omega. The third power is 1.
powers = (1, 2, 3)


def mul(x, y):
    if not x or not y:
        return 0
    return powers[(powers.index(x) + powers.index(y)) % 3]


def rank4(rows):
    pivots = {}
    for row in rows:
        w = list(row)
        for i in range(len(w)):
            x = w[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [mul(mul(x, x), v) for v in w]
                break
            w = [a ^ mul(x, b) for a, b in zip(w, pivots[i])]
    return len(pivots)


def bilinear(a, x, y):
    return sum(a[2*i + j]*x[i]*(y[j]-x[j]) for i, j in product(range(2), repeat=2)) % 3


def phases():
    words = list(product(range(2), repeat=2))
    mats = list(product(range(3), repeat=4))
    ranks = {a: rank((a[:2], a[2:]), 3) for a in mats}
    table = {a: [[bilinear(a, x, y) for y in words] for x in words] for a in mats}
    phases = {a: [[powers[v] for v in row] for row in table[a]] for a in mats}
    for a in mats:
        assert rank4(phases[a]) <= 3**ranks[a]
    for m, z in product(mats, repeat=2):
        transforms = [tuple((j*v-c) % 3 for v, c in zip(m, z)) for j in range(3)]
        p, q, r = (phases[a] for a in transforms)
        filt = [[x ^ y ^ z for x, y, z in zip(*rows)] for rows in zip(p, q, r)]
        for i, j in product(range(4), repeat=2):
            assert bool(filt[i][j]) == (table[m][i][j] == 0)
            if i == j:
                assert filt[i][j] == 1
        assert 2*ranks[m] <= sum(ranks[a] for a in transforms)
    for w, c, s in product(range(3), repeat=3):
        assert ((w+s)**2+c*w - ((w+s+2*c)**2-c*s-(2*c)**2)) % 3 == 0
    print("6561 shifted phase filters and ternary rank lines, 27 translations")


def plane():
    pts = list(product(range(3), repeat=2))
    lines = {tuple(j for j, (x, y) in enumerate(pts) if (a*x+b*y) % 3 == c)
             for a, b in pts[1:] for c in range(3)}
    assert len(lines) == 12
    assert len({p for line in lines for p in combinations(line, 2)}) == 36
    worst = max(sum(len({f[j] for j in line}) - 1 for line in lines)
                for f in product(range(3), repeat=9))
    assert worst <= 18
    # Every nonzero step in this plane is invertible over the ternary field.
    assert all(rank([[a, b], [-b, a]], 3) == 2 for a, b in pts[1:])
    print("19683 coefficient functions on the 12 lines, maximum total charge", worst)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b)) % 3


def code_and_bridge():
    inputs = list(product(range(3), repeat=4))
    # Use one representative per projective point. Only a small finite test.
    code = [u for u in inputs[1:] if next(i for i in u if i) == 1]
    supports = [[row for row in code if dot(row, x)] for x in inputs[1:]]
    assert len(code) == 40
    assert all(len(rows) == 27 and rank(rows, 3) == 4 for rows in supports)
    # Each of the 80 nonzero words gives a surjective diagonal-weight map.
    rng = Random(3)
    edges = [(i, rng.randrange(40)) for i in range(40)]

    def encode(x):
        return [dot(row, x) for row in code]

    def add(x, y):
        return [(a+b) % 3 for a, b in zip(x, y)]

    def sub(x, y):
        return [(a-b) % 3 for a, b in zip(x, y)]

    def q(x):
        a = encode(x)
        return [a[i]*a[j] % 3 for i, j in edges]

    for x, y in product(inputs, repeat=2):
        left, right = encode(x), encode(y)
        h = [(left[i]*right[j]+left[j]*right[i]) % 3 for i, j in edges]
        bridge = sub(q(add(x, y)), q(x))
        assert sub(bridge, q(y)) == h
        if y == inputs[0]:
            assert not any(bridge)
    print("80 full-rank restrictions of the code and 6561 polarized differences")


def pairing():
    # A round-robin decomposition. A matching has a fixed switch pattern
    # across all cuts. Its edge and terminal bits are pinned together.
    m = 12
    labels = [1 << (i % 6) for i in range(m)]
    indices = range(m)
    matchings = [
        [(m-1, c)] + [((c+i) % (m-1), (c-i) % (m-1)) for i in range(1, m//2)]
        for c in range(m-1)]
    assert len({tuple(sorted(pair)) for matching in matchings for pair in matching}) == 66

    def orth(i, j):
        return (labels[i] & labels[j]).bit_count() % 2 == 0

    def compatible(edges):
        return all(orth(i, j) for i, j in combinations([i for e in edges for i in e], 2))

    cuts = count = holes = 0
    smallest = 1000
    for size in range(4, 7):
        for side in combinations(indices, size):
            cuts += 1
            choices = []
            for matching in matchings:
                cross = [(i, j) if i in side else (j, i)
                         for i, j in matching if (i in side) != (j in side)]
                choices.append([p for p in combinations(cross, 2) if compatible(p)])
            best = max(choices, key=len)
            smallest = min(smallest, len(best))
            for x, y in product(best, repeat=2):
                count += 1
                left = [i for i, _ in x]
                right = [j for _, j in y]
                reached = all(orth(i, j) for i, j in combinations(left+right, 2))
                filtered = all(orth(i, j) for i in left for j in right)
                assert reached == filtered
                bit = x == y if reached else (left[0]+right[-1]) % 2
                assert (bit and filtered) == (x == y)
                holes += int(not reached)
    assert smallest >= 2 and holes
    print(cuts, "balanced cuts, least labels", smallest, "cells", count, "free", holes)


def markers():
    # A four-pattern ternary span in systematic form. The first four
    # coordinates are marker bits and the last six are additional switches.
    pats = [(1, 0, 0, 1, 1, 0), (1, 1, 0, 0, 0, 0),
            (0, 1, 0, 1, 0, 1), (0, 0, 1, 0, 1, 1)]

    def response(v):
        syndrome = tuple((v[4+j] - sum(v[i]*pats[i][j] for i in range(4))) % 3
                         for j in range(6))
        return syndrome + tuple(x*y for x, y in combinations(v[:4], 2))

    words = list(product(range(2), repeat=10))
    fibers = {}
    for v in words:
        fibers.setdefault(response(v), set()).add(v)
    default = response((0,) * 10)
    assert len(fibers[default]) == max(map(len, fibers.values())) == 5
    for i in range(4):
        assert tuple(int(i == j) for j in range(4)) + pats[i] in fibers[default]
    for left, right in product(product(range(3), repeat=3), repeat=2):
        for x, y in zip(left, right):
            assert (3*x + 3*y) % 3 == 0
    print("1024 switch assignments, largest fiber 5, 729 pairs of coefficient vectors")


def redesign():
    # Local identities for every ternary coefficient and both offsets.
    def signs(c):
        return (c, c) if c else (1, 2)

    def total(x, m):
        return m*m + (m+x)**2 + (m-x)**2

    for x, m, n, c in product(range(3), repeat=4):
        a, b = signs(c)
        assert (a*total(x, m) + b*total(x, n) - c*x*x) % 3 == 0

    # A small causal example. All past squares are available, and all
    # get nonzero coefficients even when their original term is unused.
    size = 6
    unit = [tuple(int(i == j) for i in range(size)) for j in range(size)]

    def combine(x, y, a=1):
        return tuple((i + a*j) % 3 for i, j in zip(x, y))

    def line(x):
        return min(x, tuple(-j % 3 for j in x))

    def request(xs, prefix):
        taken = set(map(line, prefix))
        rows = list(prefix)
        for x in xs:
            for _ in range(2):
                for m in product(range(3), repeat=size):
                    batch = m, combine(m, x), combine(m, x, -1)
                    used = set(map(line, batch))
                    if (len(used) == 3 and used.isdisjoint(taken)
                            and all(sum(int(bool(v)) for v in z) >= 3 for z in used)):
                        taken.update(used)
                        rows.extend(batch)
                        break
                else:
                    raise AssertionError("no fresh directions")
        assert len(rows) == len(taken)
        return rows

    def obs(word, rows, coeff, const):
        weights = [s for c in coeff for s in signs(c % 3) for _ in range(3)]
        assert len(weights) == len(rows) and all(weights)
        return (const+sum(s*dot(a, word)**2 for s, a in zip(weights, rows))) % 3

    u = combine(unit[0], unit[1], 2)
    v = combine(unit[2], unit[3])
    common = request(unit + [combine(u, v), combine(u, v, -1)], [])
    later = {}
    for j in range(3):
        w = combine(unit[3], unit[5], j)
        later[j] = request([combine(unit[1], w), combine(unit[1], w, -1)], common)
    counts = [0]*3
    for x in product(range(2), repeat=size):
        f = obs(x, common, [0, 0, 1, 1, 1, 0, 1, -1], 2)
        assert f == ((x[0]+2*x[1]+1)*(x[2]+x[3])+x[4]+2) % 3
        g = obs(x, later[f], [f, 0, 0, 0, 0, 0, 0, 0, 1, -1], f)
        assert g == (x[1]*(x[3]+f*x[5])+f*x[0]+f) % 3
        counts[f] += 1
    assert all(counts)
    print("81 sign choices with offsets, 64 two-step runs split", counts,
          "first and last square counts", len(common), len(later[0]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    phases()
    plane()
    code_and_bridge()
    pairing()
    markers()
    redesign()
