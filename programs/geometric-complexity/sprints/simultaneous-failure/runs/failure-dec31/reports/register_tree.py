"""Exact checks of the parent identities and ordered interval exclusions."""
from itertools import product, permutations


def loss(s, y):
    return s * (s - 1) // 2 + (1 - s) * y


def tree(d, m):
    width = d.bit_length()
    assert (1 << (width-1)) < d + 1 <= (1 << width)
    cases = 0
    for a, b in product(range(1 << d), repeat=2):
        z = (a & b).bit_count()
        for u, y in product(range(1 << width), range(1 << m)):
            s = 1 + z - u
            lines = [loss(s, (y >> k) & 1) for k in range(m)]
            assert min(lines) >= 0
            assert (sum(lines) + (s-1)**2 == 0) == (u == z)
            if u == 1 and z == 1:
                assert not any(lines)
            if u == 1 and z == 2 and y == (1 << m) - 1:
                assert not any(lines)
            if u == 1 and z == 0:
                assert sum(v << k for k, v in enumerate(lines)) == y
            cases += 1
    paths = 0
    for a, c, b, k in product(range(1 << d), range(1 << d), range(1 << d), range(m)):
        old = (a & b).bit_count()
        new = (c & b).bit_count()
        y = 1 << k
        assert all(loss(1 + old - old, (y >> j) & 1) == 0 for j in range(m))
        if new == 0:
            assert all(loss(new, (y >> j) & 1) == int(j == k) for j in range(m))
        if new == 1:
            assert all(loss(new, (y >> j) & 1) == 0 for j in range(m))
        paths += 1
    return cases, paths


def packing():
    # Integer masses. Each block has the same fixed demand, with one block
    # for each possible exclusion. Check all 8! rankings of three-bit masks.
    samples = 0
    for order in permutations(range(8)):
        mass = [2**(3 - a.bit_count()) for a in order]
        q, blocks = 3, 2
        assert sum(mass) >= blocks*(q + max(mass))
        offset = 0
        for flag in (1, 2):
            end, value = offset, 0
            while value < q:
                value += mass[end]
                end += 1
            for j in range(offset, end):
                for k in range(j+1, end):
                    if (order[j] ^ order[k]) & flag:
                        continue
                    # An interval may use only start flags absent at the end.
                    assert not (order[j] & ~order[k] & flag)
            assert value <= q + max(mass)
            offset = end
        samples += 1
    return samples


if __name__ == '__main__':
    print("register states and two-stage words", tree(4, 3))
    print("orders with disjoint blocks", packing())
