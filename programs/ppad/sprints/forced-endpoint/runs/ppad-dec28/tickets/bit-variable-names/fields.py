"""Synthetic field pool, mask, and adaptive exposure checks."""
from itertools import product
from collections import Counter
from sample import irreducibles, remainder


def mul(x, y, f):
    z = 0
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        y >>= 1
    return remainder(z, f)


def pool(b=9, d=2):
    h, ell = b//3, b*d
    f = next(irreducibles(h))
    table = []
    for x in range(1 << h):
        words = []
        for v in range(1 << h):
            a, width = 0, 0
            while width < ell:
                a = (a << h) | v
                width += h
                v = mul(x, v, f)
            words.append(a >> (width-ell))
        table.append(words)
    return table


def masks():
    b, d = 9, 2
    h, ell = b//3, b*d
    n, m = 1 << b, 1 << ell
    table = pool()
    groups = [{z ^ (n+j) for row in table for z in row} for j in (1, 2, 3)]
    expected = 1+(1 << h)*((1 << h)-1)
    assert all(len(g) == expected and n < min(g) and max(g) < m for g in groups)
    assert len(set().union(*groups)) == 3*expected
    for j, g in enumerate(groups, 1):
        for z in g:
            index = z >> (ell-h)
            second = (z >> (ell-2*h)) % (1 << h)
            if index == 0:
                assert z == n+j
            else:
                assert sum(row[index] ^ (n+j) == z for row in table) == 1
                assert any(row[index] ^ (n+j) == z and
                           mul(x, index, next(irreducibles(h))) == second
                           for x, row in enumerate(table))
    # Each subspace has a basis at the binary unit indices.
    bases = [[row[1 << j] for j in range(h)] for row in table]
    histogram = Counter()
    for mask in range(1, 1 << ell):
        roots = sum(all((a & mask).bit_count() % 2 == 0 for a in basis)
                    for basis in bases)
        assert roots <= (ell-1)//h
        histogram[roots] += 1
    print("field pool cardinality, mask counts by number of roots",
          expected, sorted(histogram.items()))


def adaptive():
    # Degree below three over 16 elements. Keep three bits per evaluation.
    f = next(irreducibles(4))
    table = pool()
    # One fixed linear equation vanishing at each prescribed field point.
    by_root = {}
    for mask in range(1 << 12, 1 << 18, 1 << 12):
        roots = tuple(x for x, row in enumerate(table)
                      if all((v & mask).bit_count() % 2 == 0 for v in row))
        if len(roots) == 1:
            by_root[roots[0]] = mask
    assert len(by_root) == 8
    histories = Counter()
    event = 0
    for a, b, c in product(range(16), repeat=3):
        def read(i):
            return (a ^ mul(i, b ^ mul(i, c, f), f)) >> 1

        first = read(0)
        second = read(first+1)
        third = read(9+((first+second) % 7))
        histories[first, second, third] += 1
        # Changing the chosen mask after observing one value and again after two.
        event += all((v & by_root[first]).bit_count() % 2 == 0 for v in table[second]) and \
            all((v & by_root[second ^ 3]).bit_count() % 2 == 0 for v in table[third])
    assert len(histories) == 8**3 and set(histories.values()) == {8}
    assert event == 16**3//(8*8)
    print("adaptive histories, multiplicity, two consecutive losses",
          len(histories), 8, event)


if __name__ == "__main__":
    masks()
    adaptive()
