"""Compare complete families through a high row with families through ones."""
from fractions import Fraction
from itertools import product
from math import comb
from random import Random

from cuts import CARRIES


def ranges(b, deficit, incoming):
    # All prefix intervals are inclusive. Position zero is fixed separately.
    r = [-(v//2) for v in (b+d for d in deficit)]
    assert r[0] in (-1, 0) and 0 <= r[0]-r[-1] <= 1
    fixed = {0}
    for i in range(1, len(r)):
        if r[i] != r[i-1]:
            fixed |= {i-1, i}

    def permitted(i, a):
        return incoming is None or incoming[i]-a in CARRIES

    def groups(sign):
        cells = [{0}]
        for i in range(1, len(r)):
            options = {r[i], r[i]+1}
            if i not in fixed and sign:
                options.add(r[i]-1 if sign < 0 else r[i]+2)
            cells.append({x for x in options if permitted(i, x)})
        return cells
    return [groups(sign) for sign in (0, -1, 1)]


def family_size(lists):
    mass = 1
    for prev, here in zip(lists, lists[1:]):
        mass *= len(here)
        for x, y in product(prev, here):
            assert 1 <= 3+y-x <= 6
    return mass


def verify(w, b, deficit, incoming):
    base, down, up = ranges(b, deficit, incoming)
    n = family_size(base)
    assert n
    for i, values in enumerate(base):
        assert all(b+2*s+deficit[i] in CARRIES for s in values)
    for family in (down, up):
        all_values = set().union(*family)
        left = -min(all_values)
        assert all(left+s in CARRIES for s in all_values)
    m = max(family_size(down), family_size(up))
    k = (w-1)//2
    assert m*2**k >= n*3**k
    return n, m


def epsilon(w):
    return 16*comb(w+3, 3)*Fraction(2, 3)**((w-1)//2)


def feasible_carry(b, deficit):
    return (b+deficit)//2-b//2 <= 1


def check():
    rng = Random(807)
    checks = 0
    for w in (8, 15, 64, 127, 512):
        for b in CARRIES:
            for total in range(4):
                if not feasible_carry(b, total):
                    continue
                for _ in range(10):
                    sites = [rng.randrange(1, w+1) for _ in range(total)]
                    deficit = [sum(j <= i for j in sites) for i in range(w+1)]
                    verify(w, b, deficit, None)
                    # Make the incoming windows adversarial, constrained only
                    # to meet the old pair. This is stronger than needed.
                    inc = [0]
                    for d in deficit[1:]:
                        inc.append(-((b+d)//2)+rng.randrange(5))
                    verify(w, b, deficit, inc)
                    checks += 2
    print("prefix family comparisons", checks)
    print("bits saved against whole weight at w=1024",
          max(i for i in range(1024) if 1023*epsilon(1024)*2**i < 1))
    # Reverse order fails even without fixing endpoint carries.
    for w in range(2, 130):
        x = [5, 1]*(w//2) + [5]*(w%2)
        c = [0]
        for u in x:
            c.append(c[-1]+u-3)
            assert c[-1] in CARRIES
        assert 2*x[0]-max(range(1, 7)) > 3


if __name__ == "__main__":
    check()
