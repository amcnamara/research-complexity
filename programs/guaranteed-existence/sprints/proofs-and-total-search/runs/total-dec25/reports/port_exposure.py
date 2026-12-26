"""Finite controls for the two port encodings. All weights are exact."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, prod


def falling(x, k):
    return prod(x - i for i in range(k))


def assignments():
    # Two left and two right slots. The left ports share one activity.
    # One right port is padding. Unmatched address choices are unrestricted.
    checks = 0
    for x, y in product(range(2), repeat=2):
        active = (x, x, y, 0)
        for addr in product(range(2), repeat=4):
            charge = 0
            for u, v in product(range(2), repeat=2):
                left = active[u] * (addr[u] == v)
                right = active[2 + v] * (addr[2 + v] == u)
                charge += left - right
            assert charge == 2 * x - y
            checks += 1
    return checks


def partial(left, right):
    for k in range(min(len(left), len(right)) + 1):
        for a in combinations(left, k):
            for b in permutations(right, k):
                yield frozenset(zip(a, b, strict=True))


def terminal():
    # Four left activities with prescribed sum 9/4 against two right constants.
    z = F(9, 4)
    law = []
    for x in product(range(2), repeat=4):
        k = sum(x)
        wx = falling(z, k) * falling(4 - z, 4 - k) / factorial(4)
        all_edges = list(partial([i for i in range(4) if x[i]], range(2)))
        weights = {}
        for a in reversed(all_edges):
            weights[a] = F(1) / falling(z, len(a)) - sum(
                w for b, w in weights.items() if a < b
            )
        assert sum(weights.values()) == 1
        law.extend((x, a, wx * w) for a, w in weights.items())
    assert sum(w for _, _, w in law) == 1
    assert any(w < 0 for _, _, w in law)
    count = 0
    for side, length in enumerate([4, 2]):
        for p in range(length):
            for marked in partial(range(4), range(2)):
                if len(marked) > 1 or any(e[side] == p for e in marked):
                    continue
                for bit in (None, 0, 1, 2, 3):
                    active = F(0)
                    residual = F(0)
                    for x, edges, w in law:
                        if not marked <= edges or (bit is not None and not x[bit]):
                            continue
                        xp = 1 if side else x[p]
                        active += w * xp
                        residual += w * (xp - sum(e[side] == p for e in edges))
                    expected = 0 if side else (z - 2) * active / (z - len(marked))
                    assert residual == expected
                    count += 1
    return len(law), count


def expansion():
    # Unmatched addresses default to zero. Evaluate every test on L0, R0, L1.
    # Opposite endpoints may require the very same edge.
    slots = range(4)
    ports = ((0, 0), (1, 0), (0, 1))
    atoms = list(partial(slots, slots))
    address = [
        tuple(next((e[1 - side] for e in a if e[side] == i), 0) for side, i in ports)
        for a in atoms
    ]
    masks = [tuple((m >> i) & 1 for i in slots) for m in range(16)]
    values = {}
    for a in atoms:
        values[a] = sum(1 << j for j, b in enumerate(atoms) if a <= b)
    # Encode vectors of integer evaluations separately for each atom.
    universe = (1 << len(atoms)) - 1
    allowed = [
        [sum(1 << j for j, x in enumerate(address) if f[x[k]]) for f in masks]
        for k in range(3)
    ]
    checked = 0
    for tests in product(range(16), repeat=3):
        terms = [(frozenset(), 1)]
        target = universe
        for k, (side, i) in enumerate(ports):
            f = masks[tests[k]]
            target &= allowed[k][tests[k]]
            out = []
            for a, w in terms:
                fixed = next((e[1 - side] for e in a if e[side] == i), None)
                if fixed is not None:
                    if f[fixed]:
                        out.append((a, w))
                    continue
                if f[0]:
                    out.append((a, w))
                for j in slots:
                    if f[j] == f[0] or any(e[1 - side] == j for e in a):
                        continue
                    e = (j, i) if side else (i, j)
                    out.append((a | {e}, w * (f[j] - f[0])))
            terms = out
            # toy normalization 1/4 per new edge, at most four extensions
            assert sum(4 ** (k + 1 - len(a)) * abs(w) for a, w in terms) <= 8 ** (k + 1)
        # Count multiplicities at every atom (integer addition of bitsets
        # alone could conceal carries from an incorrect expansion).
        sums = [0] * len(atoms)
        for a, w in terms:
            hits = values[a]
            while hits:
                bit = hits & -hits
                sums[bit.bit_length() - 1] += w
                hits -= bit
        assert all(y == (target >> j) & 1 for j, y in enumerate(sums))
        checked += 1
    return len(atoms), checked


if __name__ == "__main__":
    print("raw assignments", assignments())
    print("terminal atoms, defects", terminal())
    print("partial matchings, test tuples", expansion())
