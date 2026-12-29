"""Exact finite controls for conditioning, shared paths and retained rows."""
from fractions import Fraction as F
from itertools import combinations, product


def independent_triple(x, y, z):
    return bool(x and y and x != y and z not in (0, x, y, x ^ y))


def bridge():
    # Ambient 7, W the first two axes. Fixed endpoint lists (1,2,4)
    # and (2,1,8). One fresh early row and two fresh core rows between.
    # Independence modulo each endpoint uses only the top five bits.
    both = left = right = 0
    for vectors in product(range(32), repeat=3):
        a = independent_triple(*(x & ~1 for x in vectors))
        b = independent_triple(*(x & ~2 for x in vectors))
        left += a
        right += b
        both += a and b
    one = F(15*14*12, 16**3)
    joint = F(both, 32**3)
    assert F(left, 32**3) == F(right, 32**3) == one
    assert max(0, 2*one-1) <= joint <= one and joint != one**2
    # The bottom two bits are independent of all those ambient tests.
    early = full = 0
    for a, b, c in product(range(4), repeat=3):
        early += bool(a)
        full += bool(a and (b not in (0, a) or c not in (0, a)))
    assert F(early, 64) == F(full, early) == F(3, 4)
    print("bridge triples", 128**3, "ambient joint", joint,
          "false product", one**2, "all pass", joint*F(full, 64))


def menus():
    # Four endpoint rows and two spare coordinates on the smaller space.
    # Keep two endpoint rows, refill two. All prefix menus see one draw.
    pairs = list(combinations(range(4), 2))
    counts = [0]*len(pairs)
    any_bad = 0
    for x, y in product(range(64), repeat=2):
        outcomes = []
        for j, (a, b) in enumerate(pairs):
            mask = 48 | (1 << a) | (1 << b)
            bad = (x & mask) == 0 or (y & mask) == 0 or ((x ^ y) & mask) == 0
            counts[j] += bad
            outcomes.append(bad)
        any_bad += any(outcomes)
    assert all(F(c, 64**2) == 1-F(15*14, 16**2) for c in counts)
    assert counts[0] < any_bad <= sum(counts)
    print("six row menus, one draw", counts[0], any_bad, "of", 64**2)
    # Three new rows, one spare coordinate. Two independent combinations
    # vanish on that coordinate. Enumerate their two remaining images.
    for x, y in product(range(512), repeat=2):
        assert min(x.bit_count(), y.bit_count(), (x ^ y).bit_count()) <= 6
    print("unrestricted adaptive menu", 512**2, "forced defects")


def charges():
    # An unusable endpoint suppresses both incident tests. Conditional
    # risks differ between usable endpoint histories, but each is bounded.
    E = F(0)
    q = F(1, 32)
    atom = F(1, 256)
    pair = F(0)
    marginal = F(0)
    for mode, mass in enumerate((atom, F(1, 2), F(1, 2)-atom)):
        p = [0, q/2, q][mode]
        marginal += mass*p
        pair += mass*p*p
        for a, b in product((0, 1), repeat=2):
            weight = 4*int(mode == 0)+a+b
            E += mass*p**(a+b)*(1-p)**(2-a-b)*2**weight
    assert marginal**2 < pair <= q**2
    assert E <= (1+15*atom)*(1+q)**2
    assert atom > atom**2
    print("two-edge moment", E, "bound", (1+15*atom)*(1+q)**2)


if __name__ == "__main__":
    bridge()
    menus()
    charges()
