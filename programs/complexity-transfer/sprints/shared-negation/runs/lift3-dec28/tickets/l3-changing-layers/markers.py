"""Finite checks for the marker charge, clipping polynomial and path."""
from itertools import permutations, product
from math import comb
from random import Random


def path_test():
    cases = 0
    for n in range(1, 8):
        for y in product(range(2), repeat=n):
            # Each internal list is a coset of the same two-bit space.
            lists = [{(b, b ^ bit) for b in range(2)} for bit in y]
            assert all({(a ^ c, b ^ d) for a, b in choices for c, d in choices}
                       == {(0, 0), (1, 1)} for choices in lists)
            for missing in [None] + list(range(n+2)):
                states = {0, 1} if missing == 0 else {1}
                for j, valid in enumerate(lists, 1):
                    states = ({0, 1} if missing == j
                              else {b for a, b in valid if a in states})
                possible = missing == n+1 or 0 in states
                assert possible == (missing is not None or sum(y) % 2 == 1)
                cases += 1
    return cases


def charge_test():
    # No restriction on the dependence between two consecutive word
    # changes. Maximal partial obligations count only satisfied literals.
    rng = Random(221)
    trials = 0
    for m in range(1, 6):
        for k in range(4):
            data = list(product(range(2), repeat=3))
            words = {}
            slots = {}
            for y in data:
                for z in range(1 << m):
                    prev = [z ^ (1 << i) for i in range(m) if z >> i & 1]
                    low = max((words[y, x] for x in prev), default=0)
                    w = words[y, z] = rng.randrange(low, 1 << k)
                    keep = [slots[y, x] for x in prev if words[y, x] == w]
                    val = rng.randrange(1 << m)
                    for other in keep:
                        val |= other
                    slots[y, z] = val
            for order in permutations(range(m)):
                err = missing = z = 0
                for i in order:
                    nxt = z | (1 << i)
                    for y in data:
                        bit = slots[y, nxt] >> i & 1
                        sign = sum(y) % 2
                        err += int(bit != sign)
                        missing += (1 - (slots[y, z] >> i & 1)) if sign else bit
                    z = nxt
                assert err <= missing + len(data)//2 * ((1 << k)-1)
                trials += 1
    return trials


def clip_test():
    cases = 0
    for q in range(1, 7):
        for veto, trigger, budget in product(range(1 << q), range(1 << q), range(1, q+1)):
            t = veto.bit_count()
            out = False
            for j in range(q):
                other = t - (veto >> j & 1)
                inv = any(min(t, budget) <= s <= other for s in range(budget))
                out |= bool((trigger >> j & 1) and inv)
            u = (trigger & ~veto).bit_count()
            assert out == ((4*budget - 2 - 4*t)*u - 1 > 0)
            cases += 1
    return cases


def degree_test():
    # Arbitrary symmetric sign polynomials with roots on half integers.
    # Check both orientations and all odd/even inputs by binomial weights.
    trials = 0
    for n in range(1, 12):
        for roots in range((1 << n)-1):
            d = roots.bit_count()
            floor = sum(comb(n, j) for j in range(1+(n-d-1)//2))
            err = 0
            for w in range(n+1):
                sign = (roots >> w).bit_count() % 2 == 0
                if sign != bool(w % 2):
                    err += comb(n, w)
            assert min(err, (1 << n)-err) >= floor
            trials += 2
    return trials


if __name__ == "__main__":
    print(path_test(), "segment tests,", charge_test(), "paths,", clip_test(),
          "clipped terms,", degree_test(), "symmetric sign tests")
