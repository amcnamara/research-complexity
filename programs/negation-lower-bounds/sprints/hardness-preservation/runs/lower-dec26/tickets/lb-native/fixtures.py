"""Finite supports of the two-row panel projection and four broken variants."""

from collections import Counter
from itertools import combinations, product
from math import comb


def check(panels, lefts, rights, fault="", parity=0):
    # Each panel is a pair of right positions matched to left positions 0, 1.
    # The two certificate rows have one option each, requiring their own bit.
    sides = max(map(max, panels)) + 1
    markers = int(fault != "no marker")
    core = [
        *[("L", g, i, b) for g, i, b in product(range(lefts), range(2), range(2))],
        *[("R", g, i, 0) for g, i in product(range(rights), range(sides))],
        *[("C", j, i, 0) for j in range(len(panels)) for i in range(2 + markers)],
    ]
    target = 6 + markers
    filler = len(core) - 2 * target + 4 + parity
    vertices = core + [("U", i, 0, 0) for i in range(filler)] + [("Z", i, 0, 0) for i in range(4)]
    v = len(vertices)
    k = (v + 1) // 2
    assert v % 2 == parity and target + filler == k and k > 1
    address = {}
    copies = list(product(range(lefts), range(rights), range(len(panels))))
    for p, (a, b, j) in enumerate(copies):
        for i, y in enumerate(panels[j]):
            assert (a, i, b, y) not in address
            address[a, i, b, y] = 1 << (2 * p + i)

    # Each unordered pair gets just one label. -1 means absent, 0 is fixed
    # present, and a positive power of two denotes a required input flag.
    def label(x, y):
        (u, a, i, bit), (w, b, j, _) = x, y
        if w == "Z":
            return -1
        if w == "U":
            return 0
        if u == w == "C":
            return 0 if a == b and i != j else -1
        if u == w:
            return 0 if i != j and (a == b or fault == "group") else -1
        if w == "C":
            if u == "L":
                return 0 if i != j or bit == 1 else -1
            return 0 if i in panels[b] or fault == "right" else -1
        assert (u, w) == ("L", "R")
        return address.get((a, i, b, j), 0) if bit else 0

    labels = {(x, y): label(x, y) for x, y in combinations(vertices, 2)}
    assert len(labels) == comb(v, 2)
    assert Counter(l for l in labels.values() if l > 0) == Counter(address.values())
    # Isolates cannot join a k-set. Fillers can join every non-isolate.
    # Thus it suffices to enumerate the supports of ALL target-subsets of the core.
    supports = set()
    for choice in combinations(core, target):
        mask = 0
        for edge in combinations(choice, 2):
            mask |= labels[edge]
            if mask < 0:
                break
        if mask >= 0:
            supports.add(mask)
    errors = {}
    for flags in range(1 << (2 * len(copies))):
        exact = any(flags >> (2 * p) & 3 == 3 for p in range(len(copies)))
        projected = any(flags & s == s for s in supports)
        if exact != projected:
            errors[flags] = "extra" if projected else "missing"
    return errors


def budgets():
    checked = 0
    for c, degree, h in product((1, 3, 5, 11, 127), range(1, 20), range(6, 34)):
        for v in (2**h - 1, 2**h, 2**h + 1, 2**h + 2):
            n = comb(v, 2)
            ell = n.bit_length() - 1
            H = ell - (ell.bit_length() - 1)
            m = c * (degree + 1) * (ell + 1)
            q = H - (2048 * c * (degree + 1) - 1).bit_length()
            if q >= 0:
                assert (1 << q) * 512 * m <= n
                assert 1 << (m // c) > n**degree
                assert (n - 1).bit_length() - 1 == ell
                checked += 1
    return checked


if __name__ == "__main__":
    mixed = ((0, 1), (2, 3))
    crossed = ((0, 1), (1, 0))
    single = ((0, 1),)
    for parity in (0, 1):
        for panels, a, b in ((mixed, 1, 1), (single, 2, 1), (single, 1, 2)):
            assert not check(panels, a, b, parity=parity)
        assert check(mixed, 1, 1, "right", parity)[0b1001] == "extra"
        assert check(mixed, 1, 1, "no marker", parity)[0] == "extra"
        assert check(crossed, 1, 1, parity=parity)[0b0011] == "missing"
        for a, b in ((2, 1), (1, 2)):
            assert check(single, a, b, "group", parity)[0b1001] == "extra"
    print("96 valid and 160 adversarial truth-table rows. Budget checks:", budgets())
