"""Literal and affine order dictionaries, extra primary component and layout."""
from fractions import Fraction
from itertools import permutations, product
from math import gcd, lcm

import atlas
from active import assignment, cell, setup
from lifts import ID, SHEETS, inverse_matrix, moved_pairs  # same pinned sibling as active.py


def primary():
    p = 31
    q = 240
    modulus = p ** 2
    assert 1 + 4*q == modulus == 30**2 + 6**2 + 5**2
    assert q % 30 == 0 and gcd(q//2, p) == gcd(121, p) == 1
    involutions = [t for t in permutations(SHEETS)
                   if tuple(t[i] for i in t) == ID and len(moved_pairs(t)) == 2]
    assert len(involutions) == 15
    for t in involutions:
        rows = [[int(i == j) + q*(2*int(i == j) - int(t[i] == j) - int(t[j] == i))
                 for j in SHEETS] for i in SHEETS]
        inv = inverse_matrix(rows)
        for i, j in product(SHEETS, repeat=2):
            sign = int(i == j) - int(t[i] == j)
            assert (-q*inv[i][j] - Fraction(-120*sign, modulus)).denominator == 1
            assert inv[i][j].denominator == (modulus if sign else 1)
    for bit in (0, 1):
        raw = 1 + 120*bit
        assert lcm(modulus, raw) == modulus * raw
        assert modulus * raw // gcd(modulus * raw, modulus) == raw
        for target in (0, 1):
            literal = int(target == bit)
            assert literal == target*bit + (1-target)*(1-bit)
            assert (1+120*literal if target else 122-(1+120*literal)) == raw

    # Reuse exact elimination, slot permutation and transition tests over 31².
    old = atlas.P, atlas.R, atlas.OPTIONS
    try:
        atlas.P, atlas.R, atlas.OPTIONS = p, modulus, tuple(range(1, modulus, p))
        start = (1, 1, 1)
        for a in atlas.OPTIONS[1:]:
            atlas.check_change(3, 2, start, (a, pow(a, -1, modulus), 1), True)
        lines = {atlas.make(3, 2, (a, b, 1))[1] for a, b in product(atlas.OPTIONS, repeat=2)}
        assert len(lines) == p**2
    finally:
        atlas.P, atlas.R, atlas.OPTIONS = old
    print(f"q={q}: {len(involutions)} transports, {len(lines)} lines, {6*(p-1)} deletion charts")


def layout(n, m):
    singles, pairs, keep = setup(n, m)
    all_sites = [(i, j) for i in range(n-1) for j in
                 (range(i+1, n) if i % 2 == 0 else range(n-1, i, -1))]
    ys = assignment(n, (), {i: i ^ 1 for i in range(n)})
    for full in (True, False):
        third = set(keep[1]) - set(keep[0])
        x = ys if full else assignment(n, (1,)*m, {
            j: ((j-m)//3 + 1) % m if j < 4*m else 0 for j in range(m, n)})
        labels = singles + (pairs if full else keep[1])
        cells = {s: [] for s in all_sites}
        for a in labels:
            cells[cell(a)].append(a)
        # Reserve an even (one-based) interior position for each third port.
        path = []
        for entries in cells.values():
            assert 4 <= len(entries) <= 36
            extra = third.intersection(entries)
            assert len(extra) <= 1
            if extra:
                label, = extra
                entries.remove(label)
                entries.insert(1 + len(path) % 2, label)
            path.extend(entries)
        assert len(path) % 2 == 0 and set(path) == set(labels)
        assert third <= set(path[1:-1:2])
        assert all(sum(abs(s-t) for s, t in zip(cell(a), cell(b), strict=True)) <= 2
                   for a, b in zip(path, path[1:]))
        bits = [x[a] if isinstance(a[0], str) else x[a[0]] ^ x[a[1]] for a in path]
        assert 0 in bits and 1 in bits
        assert all((x[a] ^ x[b]) == 1 for a, b in third) or full
        print("H" if full else "D3", n, "positions", len(path), "paired free", len(path)//2-1,
              "third", len(third), "flips", bits.count(0))


if __name__ == "__main__":
    assert __debug__
    primary()
    for bits in product((0, 1), repeat=3):
        assert not all((*bits, bits[0] ^ bits[1]))
    for m in (16, 32):
        layout(11*m//2, m)
