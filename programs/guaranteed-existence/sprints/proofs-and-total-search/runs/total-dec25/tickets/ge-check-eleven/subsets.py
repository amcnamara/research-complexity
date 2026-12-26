"""Small shared input with dependent characters. Exact integer arithmetic.

The evaluation cutoff is two. The example tests the projection range and
deliberately goes beyond it as a negative control. It is not an asymptotic
instance of the relation.
"""

from collections import Counter
from itertools import product


def affine(c, slope):
    # GF(4) in the basis (1,t), with t^2 = t + 1.
    ts = (0, 2, 3, 1)[slope]
    return (c, c ^ slope, c ^ ts, c ^ ts ^ slope)


words = [affine(c, s) for c, s in product(range(4), repeat=2)]
pairs = list(product(words, repeat=2))
rows = range(len(words))
cols = range(len(pairs))
full = len(rows) * len(cols)
patterns = range(16)


def decoded(x, y0, y1):
    z = 0
    for i in range(4):
        selected = (y0[i] & ~x[i]) ^ (y1[i] & x[i])
        z |= (selected.bit_count() % 2) << i
    return z


def sign(s, z):
    return (-1)**((s & z).bit_count() % 2)


def error(z):
    return ((z >> 2) & 1) - ((z >> 1) & 1) - (z & 1)


def projections(z):
    for t in patterns:
        if t.bit_count() > 2:
            continue
        addresses = [tuple(w[i] for i in range(4) if t >> i & 1) for w in words]
        assert set(Counter(addresses).values()) == {16 // 4**t.bit_count()}
        signed = [[sign(t, v) for v in row] for row in z]
        for x, u in product(rows, repeat=2):
            gram = sum(a*b for a, b in zip(signed[x], signed[u]))
            assert gram == len(cols) * (addresses[x] == addresses[u])
    bias = [sum(sign(t, v) for row in z for v in row) for t in patterns]
    assert bias == [full] + [0]*14 + [full]
    print("Gram comparisons", 11*len(rows)**2, "four-point bias", bias[-1], "/", full)


def pullback(z):
    # Q has total mass one and signed support. Use degree two for h.
    atoms = {0: 3, 15: -2, 13: 1, 1: -1}
    q = [sum(w*sign(s, v) for v, w in atoms.items()) if s.bit_count() <= 2 else 0
         for s in patterns]
    h = [sum(q[s]*sign(s, v) for s in patterns) for v in patterns]
    a = [sum(sign(u, v) for v in range(8) if error(v)) for u in range(8)]
    # Eight times the logical coefficients, including the grouped failure.
    b = [sum(a[u]*q[t ^ u] for u in range(8)) for t in patterns]
    for v in patterns:
        assert sum(b[t]*sign(t, v) for t in patterns) == 8*h[v]*bool(error(v))
    assert sum(h[v] for row in z for v in row) == full
    # The formal mean of h times the label differs from the physical mean.
    observed = sum(h[v] for row in z for v in row if error(v))
    assert 8*observed == full*b[0] + full*b[15]
    assert b[15] and 8*observed != full*b[0]
    # Use only the trivial sign bound outside the certified range.
    bound32 = full*sum(abs(b[t])*(4 >> t.bit_count() if t.bit_count() <= 2 else 4)
                       for t in patterns)
    print("label means times", 8*full, "formal", full*b[0], "physical", 8*observed)
    return [[h[v] for v in row] for row in z], bound32


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def layers(values):
    for direction in (-1, 1):
        last = 0
        for height in sorted({direction*v for v in values.values() if direction*v > 0}):
            yield direction*(height - last), [i for i in values if direction*values[i] >= height]
            last = height


def subrectangles(z, h, bound32):
    # For every nonempty row subset compute *all* compatible columns.
    # Keeping just the positive (or just the negative) column sums is
    # optimal among every subset of these columns for absolute discrepancy.
    allowed = [sum(1 << y for y in cols if error(z[x][y])) for x in rows]
    common = [(1 << len(cols)) - 1]
    best = count = mixed = sliced = checks = 0
    shapes = set()
    for mask in range(1, 1 << len(rows)):
        common.append(common[mask & (mask - 1)] & allowed[(mask & -mask).bit_length() - 1])
        if not common[-1]:
            continue
        a, b = list(indices(mask)), list(indices(common[-1]))
        count += (1 << len(b)) - 1
        checks += 1
        sums = [sum(h[x][y] for x in a) for y in b]
        best = max(best, sum(v for v in sums if v > 0), -sum(v for v in sums if v < 0))
        if len(a) < 2 or len(b) < 2:
            continue
        failures = {error(z[x][y]) for x in a for y in b}
        if failures != {-2, -1, 1}:
            continue
        mixed += 1
        # Test one maximal rectangle of each observed shape with all
        # three errors. Vary signs and magnitudes on both sets.
        shape = (len(a), len(b))
        if shape in shapes:
            continue
        shapes.add(shape)
        f = {i: (-1)**j*(i % 5 + 1) for j, i in enumerate(a)}
        g = {i: (-1)**j*(i % 5 + 1) for j, i in enumerate(b)}
        norm = max(abs(v) for v in f.values()) * max(abs(v) for v in g.values())
        actual = sum(f[x]*g[y]*h[x][y] for x in a for y in b)
        atoms = [(r*s, sum(h[x][y] for x in aa for y in bb))
                 for r, aa in layers(f) for s, bb in layers(g)]
        assert sum(w*v for w, v in atoms) == actual
        assert sum(abs(w) for w, _ in atoms) <= 4*norm
        sliced = max(sliced, (abs(actual) + norm - 1)//norm)
    assert mixed and 0 < sliced <= 4*best and 32*best <= bound32
    print("row sets", len(common)-1, "admissible", checks, "rectangles", count,
          "three-error cases", mixed, "shapes sliced", len(shapes), "max absolute sum", best)


if __name__ == "__main__":
    matrix = [[decoded(x, *y) for y in pairs] for x in words]
    projections(matrix)
    subrectangles(matrix, *pullback(matrix))
