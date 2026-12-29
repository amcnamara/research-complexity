"""Small finite instances of the binary-linear condenser and link calculation."""
from itertools import product
from random import Random


def mul(x, y):
    # GF(16) with X^4 + X + 1.
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x <<= 1
        if x & 16:
            x ^= 19
    return z


def fourth(x):
    return mul(mul(x, x), mul(x, x))


def common(left, right):
    assert len(left) == len(right) == 16
    values = {0: 0}
    for v in sorted(left & right):
        if v not in values:
            b = len(values)
            values.update({x ^ v: y ^ b for x, y in list(values.items())})
    basis = len(values)
    for space in (left, right):
        d = basis
        for v in sorted(space):
            if v not in values:
                values.update({x ^ v: y ^ d for x, y in list(values.items())})
                d *= 2
        assert d == 16
    for v in range(256):
        if v not in values:
            values.update({x ^ v: y for x, y in list(values.items())})
    for x in range(256):
        for b in range(8):
            assert values[x ^ (1 << b)] == values[x] ^ values[1 << b]
    return values


def audit():
    rng = Random(965)
    field = range(16)
    # P = Z^2+Z+c has no root. Then Z^4 = Z+c+c^2 modulo P.
    c = next(v for v in field if all(mul(x, x) ^ x ^ v for x in field))
    inputs = list(product(field, repeat=2))
    tables = []
    colors = []
    bad = 0
    for t in field:
        def cond(x, y):
            return (x ^ mul(t, y)) + 16*(fourth(x) ^ mul(fourth(y), t ^ c ^ mul(c, c)))
        vals = [cond(x, y) for x, y in inputs]
        tables.append(vals)
        left = {cond(x, 0) for x in field}
        right = {cond(0, y) for y in field}
        if min(len(left), len(right)) < 16:
            bad += 1
            continue
        proj = common(left, right)
        colors.append([proj[v] for v in vals])
        for z in field:
            pairs = [(x, y) for (x, y), v in zip(inputs, vals) if proj[v] == z]
            assert len(pairs) == len({x for x, _ in pairs}) == len({y for _, y in pairs}) == 16
    assert len(colors) and bad <= 12
    tests = 0
    for count in range(1, 17):
        for _ in range(80):
            atoms = rng.sample(range(256), count)
            weights = [rng.randrange(1, 400) for _ in atoms]
            assert sum(len({row[i] for i in atoms}) for row in tables) >= 10*count
            kept = 0
            for row in tables:
                largest = {}
                for i, w in zip(atoms, weights):
                    largest[row[i]] = max(w, largest.get(row[i], 0))
                kept += sum(largest.values())
            assert kept >= 10*sum(weights)
            tests += 1
    # The ordered group bound for unnormalized links with many small atoms.
    for _ in range(256):
        weights = sorted([rng.randrange(400) for _ in inputs], reverse=True)
        W = max(sum(weights), 16*weights[0])
        assert 16*sum(weights[::16]) <= 2*W
    # Check the frequency bound in the final binary projection with two blocks.
    for x, y in inputs[1:]:
        values = [mul(x, t) ^ mul(y, mul(t, t)) for t in field]
        assert max(map(values.count, field)) <= 2
    print("condensers, good, permutations", len(tables), len(colors), len(colors)*16)
    print("weighted subsets, groupings, nonzero masks", tests, 256, len(inputs)-1)


if __name__ == "__main__":
    audit()
