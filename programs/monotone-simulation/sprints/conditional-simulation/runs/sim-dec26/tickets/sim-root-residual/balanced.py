"""Joint versus separate matching and invariance under adding fixed bits."""
from itertools import combinations, product
from math import comb
from fractions import Fraction


def control():
    # One essential bit in each block. Two choices of one bit per fresh
    # pair, two such pairs in each damaged block. Unbroken blocks add bit 1.
    s = 8
    blocks = range(s)
    bags = [()] + [(i,) for i in blocks]
    families = {}
    for t in (1, 4):
        damage_sets = list(combinations(blocks, t))
        families[t] = []
        for damage in damage_sets:
            offer = tuple(j not in damage for j in blocks)
            assert not all(offer)
            families[t].append(offer)
        assert all(any(row[j] for row in families[t]) for j in blocks)
    tests = residual_pairs = 0
    minimum = Fraction(1)
    for one, two in product(bags, repeat=2):
        u = set(one + two)
        mass = Fraction(0)
        for t, prob in ((1, Fraction(3, 4)), (4, Fraction(1, 4))):
            rows = families[t]
            agree = sum(all(row[j] for j in u) for row in rows)
            assert agree == comb(s-len(u), t) > 0
            mass += prob * Fraction(agree, len(rows))
        minimum = min(mass, minimum)
        # Fix an agreeing four-block deficit. Varying paired choices gives
        # 256 high offers of which 128 have even parity and distances >= 4.
        broken = set(sorted(set(blocks)-u)[:4])
        words = []
        for choices in product((2, 4), (8, 16), repeat=4):
            if sum(bit in (4, 16) for bit in choices) % 2:
                continue
            it = iter(choices)
            full = tuple(next(it) | next(it) if j in broken else 3 for j in blocks)
            assert all(bit.bit_count() == 2 for bit in full)
            assert all(full[j] & 1 for j in u) and not all(bit & 1 for bit in full)
            word = sum(bit << (5*j) for j, bit in enumerate(full) if j not in u)
            # Adding zero coordinates in a changing block and a fixed core
            # outside it does not alter residual distances.
            lifted = 1 | sum(bit << (1+6*j) for j, bit in enumerate(full) if j not in u)
            words.append((word, lifted))
        assert len(words) == 128
        for (x, a), (y, b) in combinations(words, 2):
            assert (x ^ y).bit_count() == (a ^ b).bit_count() >= 4
            residual_pairs += 1
        tests += 1
    assert minimum == Fraction(69, 112)
    return tests, minimum, residual_pairs


if __name__ == "__main__":
    print("pairs of bags, minimum local match, distances", *control())
