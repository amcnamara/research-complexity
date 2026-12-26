"""Finite checks for the fixed layout, raw restrictions and certificate costs.

Run python3 check.py with assertions enabled. No external packages.
"""
from itertools import product
from math import comb, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def layout():
    # These lengths avoid floating logarithms altogether.
    for r in range(5, 10):
        log_n = 2**r
        n = 2**log_n
        limit = log_n**2 * r**3
        m = next(p for p in range(limit, 2 * limit) if prime(p))
        w = isqrt(n // 8)
        q = comb(w, 2)
        j = (q // m).bit_length() - 1
        b = m
        for _ in range(j - 1):
            b = 2 * b + m
        assert j >= 1 and m << j <= q < m << (j + 1)
        assert 8 * w**2 <= n < 8 * (w + 1)**2
        assert 2 * b == m * (2**(j + 1) - 2)
        assert 2 * b + q <= 3 * q - 2 * m < n
        # Scores use the edge count at this n, and integer ceil(log log log Q).
        log_q = q.bit_length() - 1
        base = log_q - (log_q.bit_length() - 1)
        d = 0
        while 2 ** (2 ** (2**d)) < q:
            d += 1
        print(f"log2 n={log_n}, m={m}, j={j}, B(Q)-d={base-d}, parity(w)={w % 2}")


def monotone(n):
    """All increasing truth tables in numeric little-endian input order."""
    if not n:
        return [(0,), (1,)]
    layer = monotone(n - 1)
    return [x + y for x in layer for y in layer if all(a <= b for a, b in zip(x, y))]


def visible(table, bits):
    return sum(1 << i for i in range(bits)
               if any(table[a] != table[a ^ (1 << i)] for a in range(len(table))))


def certs(table, mask):
    # Extremal completions with the mask all zero or all one.
    return (table[(len(table) - 1) ^ mask] == 0, table[mask] == 1)


def majority(x, y, z):
    return int(x + y + z >= 2)


def face_checks():
    # Two 2-bit children, one root bit. Even for a constant root the
    # adversary may read the now ignored root bit.
    signals = [(g, visible(g, 4)) for g in monotone(5)]
    assert len(signals) == 7581
    rows = 0
    for t, root in product(monotone(2)[1:-1], monotone(1)):
        def index(x, y, z):
            return x + 4*y + 16*z

        def target(x, y, z):
            return majority(t[x], t[y], root[z])

        # Find the qualifying faces from the output, without using the
        # endpoint/certificate characterization or the mismatch rule.
        faces = []
        for s, z in product(range(4), range(2)):
            for pairs in ([(i, s, z) for i in range(4)], [(s, i, z) for i in range(4)]):
                if tuple(target(*p) for p in pairs) == t:
                    faces.append(tuple(index(*p) for p in pairs))
        supports = set()
        for g, mask in signals:
            if all(len({g[i] for i in face}) > 1 for face in faces):
                for z in range(2):
                    assert g[index(3, 0, z)] == g[index(0, 3, z)] == root[z]
                supports.add(mask)
        for a, b in product(range(4), repeat=2):
            mask = a + 4*b
            feasible = any(s & mask == s for s in supports)
            expected = all(certs(t, v)[bit] for v in (a, b) for bit in root)
            assert feasible == expected, (t, root, a, b)
            rows += 1
    print(f"checked {len(signals)} signals on five bits, {rows} mask comparisons")


def costs(table):
    masks = range(len(table))
    return tuple(min(a.bit_count() for a in masks
                     if all(certs(table, a)[i] for i in bits))
                 for bits in ((0,), (1,), (0, 1)))


def tree_checks():
    rows = 0
    for h in monotone(2)[1:-1]:
        t = h
        for j in (1, 2, 3):
            assert costs(t) == tuple(j * c for c in costs(h))
            rows += len(t)
            if j < 3:
                t = tuple(majority(x, y, z) for x, y, z in product(t, t, h))
    print(f"checked {rows} recursive branch masks, up to 14 bits per branch")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    layout()
    face_checks()
    tree_checks()
