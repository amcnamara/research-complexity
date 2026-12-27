"""Finite core of the fresh-sum and folded-energy obstruction.

Use Q=4, four slabs, one bit in each of two bands, and two-element
local cosets. The argument-zero column is preserved raw. Use the natural
translation periods of each planted word on the other arguments. Drop
calibration agreement on candidates, retaining these fixed groups.
"""
from collections import defaultdict
from itertools import product
from functools import reduce
from operator import xor


def mul(a, b):
    """Multiplication modulo X^2 + X + 1."""
    double = (a << 1) ^ (7 if a & 2 else 0)
    return (a if b & 1 else 0) ^ (double if b & 2 else 0)


def plant(seed, x):
    # At fixed x, position 4*u+v has bit from v+u*x.
    return sum((seed >> (v ^ mul(u, x)) & 1) << (4*u+v)
               for u in range(4) for v in range(4))


def sums(word, offset):
    # Return a two-mask representation of all unordered pair sums.
    # Each position carries its own copy of the pair sum.
    transposed = sum(((word >> (i ^ offset)) & 1) << i for i in range(16))
    return (word ^ transposed, word & transposed)


def energy(pair):
    return (pair[0].bit_count() + 4*pair[1].bit_count())//2


def slabmask(x, u, diff):
    return sum((diff >> (4*u+v) & 1) << (4*v+x) for v in range(4))


def toeplitz():
    # Columns are overlapping windows of a common 24-bit tape.
    coeff = 0x2a522a
    columns = [coeff >> c & 511 for c in range(16)]
    direct = [reduce(xor, (columns[i] for i in range(16) if v >> i & 1), 0)
              for v in range(1 << 16)]
    # Reproduce each product with a one-cell shift of the first row.
    for v in range(1 << 16):
        out = 0
        row = coeff & 65535
        for b in range(9):
            out |= ((row & v).bit_count() & 1) << b
            row = row//2 | ((coeff >> (16+b) & 1) << 15)
        assert out == direct[v]
    weight = min(v.bit_count() for v in range(1, 65536) if direct[v] == 0)
    print("Toeplitz kernel minimum nonzero weight", weight)
    assert weight > 4
    return direct


def controls():
    tag = toeplitz()
    pairs = [tuple(sums(y, t) for t in (1, 2, 3, 4, 8)) for y in range(65536)]
    energies = [tuple(energy(p) for p in row[-2:]) for row in pairs]
    eb = defaultdict(list)
    for y, e in enumerate(energies):
        eb[e].append(y)
    changed_fresh = changed_folded = together = column_disagreement = 0
    supply = {}
    for x in (1, 2, 3):
        fresh = defaultdict(list)
        for y, row in enumerate(pairs):
            fresh[row[mul(1, x)-1], row[mul(2, x)-1]].append(y)
        for seed in range(16):
            ref = plant(seed, x)
            row = pairs[ref]
            old = energies[ref]
            choices = []
            changed_folded += len(eb[old])-1
            for z in fresh[row[mul(1, x)-1], row[mul(2, x)-1]]:
                delta = z ^ ref
                changed_fresh += bool(delta)
                # Neither direction can offset a gain on another argument.
                for k in (0, 1):
                    assert energies[z][k] >= old[k]
                    if energies[z][k] == old[k]:
                        assert pairs[z][3+k] == row[3+k]
                    else:
                        column_disagreement += 1
                if energies[z] == old:
                    masks = tuple(slabmask(x, u, delta) for u in range(4))
                    if delta:
                        assert all(masks)
                        together += 1
                    choices.append(masks)
            supply[x, seed] = choices
    print("changed one-argument cases, sums only, energies only, joint, strict gains",
          changed_fresh, changed_folded, together, column_disagreement)
    assert 0 < together < min(changed_fresh, changed_folded)

    # Combine the three independent argument choices on actual slabs.
    # The 16 seeds on the raw zero argument leave every count unchanged.
    total = sparse = compatible = 0
    least_without = least_with = 65
    for seeds in product(range(16), repeat=3):
        pools = [supply[x, seed] for x, seed in enumerate(seeds, start=1)]
        for changes in product(*pools):
            masks = tuple(a | b | c for a, b, c in zip(*changes))
            if not any(masks):
                continue
            total += 1
            weight = sum(w.bit_count() for w in masks)
            least_without = min(least_without, weight)
            sparse += weight <= 16
            if all(tag[w] == 0 for w in masks):
                compatible += 1
                least_with = min(least_with, weight)
                assert weight > 16
    print("nonidentity, within 16 before check, surviving check, two minimum distances",
          total, sparse, compatible, least_without, least_with)
    assert 0 < sparse < total and 0 < compatible < total
    assert least_without <= 16 < least_with


if __name__ == "__main__":
    controls()
