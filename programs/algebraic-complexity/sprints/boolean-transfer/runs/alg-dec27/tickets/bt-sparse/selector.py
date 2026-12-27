"""Equation (3) and two-strip parity controls over F16. Only Python stdlib."""
from functools import reduce
from itertools import combinations, product
from operator import xor
from random import Random


def multiply(a, b):
    # Coordinates mod T^4+T+1 in the polynomial basis.
    value = 0
    while b:
        if b & 1:
            value ^= a
        a <<= 1
        if a & 16:
            a ^= 19
        b >>= 1
    return value


F = range(16)
mul = [[multiply(i, j) for j in F] for i in F]
inv = {i: mul[i].index(1) for i in F if i}
assert len(inv) == 15
powers = [[1] for _ in F]
for i in F:
    for _ in range(16):
        powers[i].append(mul[i][powers[i][-1]])


def coefficients(j, active, k):
    """Truncated from the start. Inputs not active contribute the factor 1."""
    b = [1] + [0] * (k - 1)
    for e in active:
        if e != j:
            z = inv[j ^ e]
            for u in reversed(range(1, k)):
                b[u] ^= mul[z][b[u - 1]]
    # Horner conversion from powers of (T-a_j) to powers of T
    c = []
    for value in reversed(b):
        c = [value] + c
        for h in range(len(c) - 1):
            c[h] ^= mul[j][c[h + 1]]
    return c


def kernel(i, c):
    return reduce(xor, (mul[p][b] for p, b in zip(powers[i], c)), 0)


def check_local():
    total = 0
    for k in range(1, 9):
        for w in range(k + 1):
            for active in combinations(range(8), w):
                for j in active:
                    c = coefficients(j, active, k)
                    for i in active:
                        assert kernel(i, c) == (i == j)
                        total += 1
    # The zero and inactive entries carry an explicit zero factor.
    # With k+1 active entries and k terms the off-diagonal can survive.
    assert kernel(1, coefficients(0, (0, 1, 2), 2)) != 0
    print("active pairs checked for k=1..8:", total)


def parity_controls():
    # Vertical pairs at one shared vertex, with all horizontal labels fixed.
    for m in range(1, 25):
        for upper, lower, choices, expected in [
            ({0}, {1}, {(0, 0), (1, 1)}, (0, 1)),
            ({0}, {0}, {(0, 0), (1, 0)}, (1, 0)),
            ({0, 1}, {0, 1}, {(0, 0), (1, 1)}, (0, 0)),
        ]:
            good = sum(u in upper and v in lower for u, v in choices)
            split = (sum(u in upper for u, v in choices)
                     * sum(v in lower for u, v in choices))
            assert (good**m % 2, split**m % 2) == expected
    print("three independent-column controls at multiplicities 1..24")


def grid_checks():
    # Row-major 3 x 3. Both horizontal seam edges belong to the upper strip.
    edges = [(i, i + 1) for i in range(9) if i % 3 < 2]
    edges += [(i, i + 3) for i in range(6)]
    inc = [[i for i, e in enumerate(edges) if v in e] for v in range(9)]
    keep = {i for i, e in enumerate(edges) if max(e) < 6}
    seam = range(3, 6)
    sizes = [1 << len(row) for row in inc]

    def index(bits, row):
        return sum(bits[e] << pos for pos, e in enumerate(row))

    full = [tuple(index(bits, row) for row in inc)
            for bits in product(range(2), repeat=12)]

    def strip_data(vertices, owned):
        masks = [sum(1 << j for j, e in enumerate(inc[v]) if e in owned)
                 for v in vertices]
        assignments = []
        for values in product(range(2), repeat=len(owned)):
            bits = dict.fromkeys(range(12), 0)
            bits.update(zip(sorted(owned), values))
            assignments.append(tuple(index(bits, inc[v]) for v in vertices))
        return vertices, masks, assignments

    top = strip_data(range(6), keep)
    bottom = strip_data(range(3, 9), set(range(12)) - keep)

    def strip(data, weights):
        vertices, masks, assignments = data
        tables = []
        for v, mask in zip(vertices, masks):
            marginal = [0] * sizes[v]
            for j, w in weights[v].items():
                marginal[j & mask] ^= w
            tables.append(marginal)
        total = 0
        for a in assignments:
            t = 1
            for row, j in zip(tables, a):
                t = mul[t][row[j]]
            total ^= t
        return total

    def trial(x, k):
        target = sum(all(i in table for i, table in zip(a, x)) for a in full) % 2
        base = [{i: 1 for i in table} for table in x]
        naive = mul[strip(top, base)][strip(bottom, base)]
        coeff = {v: {j: coefficients(j, x[v], k) for j in x[v]} for v in seam}
        total = 0
        for hs in product(range(k), repeat=3):
            left, right = base.copy(), base.copy()
            for v, h in zip(seam, hs):
                left[v] = {i: powers[i][h] for i in x[v]}
                right[v] = {j: coeff[v][j][h] for j in x[v]}
            total ^= mul[strip(top, left)][strip(bottom, right)]
        assert target == total  # all four coordinates, before projection
        return target, naive

    for cols in ((0,), (0, 1), (0, 1, 2)):
        for case, expected in enumerate(((0, 1), (1, 0), (0, 0))):
            x = [{0} for _ in inc]
            for col in cols:
                u, v, w = col, col + 3, col + 6
                north, south = edges.index((u, v)), edges.index((v, w))
                x[v].add((1 << inc[v].index(north)) |
                         ((case != 1) << inc[v].index(south)))
                if case == 0:
                    x[w] = {1 << inc[w].index(south)}
                if case == 2:
                    x[u].add(1 << inc[u].index(north))
                    x[w].add(1 << inc[w].index(south))
            assert trial(x, 2) == expected
    rng = Random(12127)
    mismatches = positives = 0
    for k in range(1, 5):
        for t in range(32):
            x = []
            for i, n in zip(rng.choice(full), sizes):
                opts = set(rng.sample(range(n), k))
                if t % 2 and i not in opts:
                    opts.remove(min(opts))
                    opts.add(i)
                x.append(opts)
            if t % 9 == 0:
                x[rng.randrange(9)].clear()
            target, naive = trial(x, k)
            mismatches += target != naive
            positives += target
    assert mismatches and positives
    print("3 x 3: 9 adversarial + 128 seeded, seeded parity-one inputs:",
          positives, "naive errors:", mismatches)


if __name__ == "__main__":
    check_local()
    parity_controls()
    grid_checks()
