"""Replay explicit witnesses. Inputs are fixed constructions, never searched."""
from itertools import product
from math import comb


def witness(m, s, r, h):
    """Return missing labels and parity-check columns, one pair per symbol."""
    atoms = []
    d, odd = divmod(r, 2)
    for g in range(s - 1):
        i = 3 * g
        x, y, z = (1 << (i + j) for j in range(3))
        for j in range(d):
            a, b = 1 << j, 1 << (j + d)
            atoms.extend([(x | y, a), (x | z, b), (y | z, a ^ b)])
        if odd:
            atoms.extend([(x | y, 1 << (r - 1)), (z, 1 << (r - 1))])
    for i in range(3 * (s - 1), m):
        atoms.extend((1 << i, 1 << j) for j in range(r))
    assert len(atoms) == m * r - (s - 1) * (3 * r // 2) <= h
    return atoms + [(0, 0)] * (h - len(atoms))


def check(m, s, r, h):
    atoms = witness(m, s, r, h)
    # Exactly the unions reached by prefixes of all words, keeping each once.
    losses = {miss for miss, _ in atoms}
    seen = {0}
    for _ in range(m - s):
        seen = {mask | miss for mask in seen for miss in losses}
    assert (1 << m) - 1 not in seen
    for i in range(m):
        excluded = [v for mask, v in atoms if mask >> i & 1]
        assert len(excluded) == r
        sums = {0}
        for v in excluded:
            sums |= {z ^ v for z in sums}
        assert len(sums) == 1 << r


def check_decoder():
    atoms = witness(8, 2, 2, 13)
    rows = []
    for word in product((0, 1), repeat=13):
        syndrome = 0
        for bit, (_, col) in zip(word, atoms):
            if bit:
                syndrome ^= col
        if not syndrome:
            rows.append(word)
    assert len(rows) == 1 << 11
    for i in range(8):
        edge = [j for j, (mask, _) in enumerate(atoms) if not (mask >> i & 1)]
        assert len(edge) == 11
        assert len({tuple(w[j] for j in edge) for w in rows}) == 1 << 11
    print("8 labels, 6 coordinates, 13 indices:", len(rows), "rows cover all eight edges")


if __name__ == "__main__":
    count = 0
    for m in (4, 8, 16):
        for s in range(1, (m + 2) // 4 + 1):
            for r in range(1, 8):
                n = m * r - (s - 1) * (3 * r // 2)
                for h in {n, n + 1}:
                    check(m, s, r, h)
                    count += 1
    print("union and rank checks:", count)
    check_decoder()
    # Check the gap between the two thresholds, including the odd boundary.
    for s in range(1, 33):
        m = 4 * s - 2
        d = 2 * m - 3 * (s - 1)
        for h in range(1, 2001):
            r = 2 * h // d
            cost = m * r - (s - 1) * (3 * r // 2)
            assert 2 * cost == d * r + (s - 1) * (r % 2)
            if cost > h:
                assert s >= 3 and r % 2 == 1 and d * ((r - 1) // 2) <= h
        # At most 2s-2 labels are unavailable when replacing a group.
        for g in range(2, s + 2):
            assert comb(g + 2 * (s - g + 1), g) <= comb(2 * s, s)
    print("rounding checks:", 32 * 2000)
