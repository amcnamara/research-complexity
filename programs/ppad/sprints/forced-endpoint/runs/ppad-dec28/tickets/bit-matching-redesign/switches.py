"""Finite validation of the varying gates, count shifts and hidden labels."""
from itertools import product
from math import comb


def state(a, t):
    return 2 * ((a >> t).bit_count() % 2) + ((a % (1 << t)).bit_count() % 2)


def switch(a, t, i, j):
    e = state(a, t)
    return a ^ ((1 << (t+i)) if e < 2 else 0) ^ ((1 << j) if e % 2 == 0 else 0)


def taps(a, t, word, d):
    # Apply AND without materializing a separate trace wire for the list tap.
    return tuple(int(word and d in (e, 3 + e % 2) and state(a, t) == e)
                 for e in range(3))


def check_slots():
    flips = gates = 0
    for t in range(1, 6):
        r = 4 ** t
        classes = [{a for a in range(r) if state(a, t) == z} for z in range(4)]
        for e, lower in enumerate(classes[:3]):
            assert len(lower) == len(classes[3]) == r // 4
            for i, j in product(range(t), repeat=2):
                # The reverse counts are equal for each prescribed pair.
                assert {switch(a, t, i, j) for a in lower} == classes[3]
                flips += len(lower)
        for a in range(r):
            for base in (r, 2*r, 3*r, 19*r):
                one_based = base + a
                assert 0 < one_based < 32*r
                assert one_based // r == base // r and one_based % r == a
            z = state(a, t)
            assert taps(a, t, False, 0) == (0, 0, 0)
            for d in range(5):
                free = z == 3 or d not in (z, 3 + z % 2)
                assert sum(taps(a, t, True, d)) == int(not free)
                assert taps(a, t, False, d) == (0, 0, 0)
                gates += 1
        # An isolated trace copy of the first list's entry would leak a state.
        a, b = min(classes[0]), min(classes[1])
        assert taps(a, t, True, 2) == taps(b, t, True, 2)
        assert (state(a, t) == 0) != (state(b, t) == 0)
    return flips, gates


def check_counts():
    shifts = 0
    for u in range(1, 129):
        weights = [comb(u, b) for b in range(u+1)]
        m = max(weights)
        den = 2 ** u
        assert m*m*u <= 2*den*den
        assert sum(abs(a-b) for a, b in zip([0]+weights, weights+[0])) == 2*m
        kept = weights[:3*u//4+1]
        w = sum(kept)
        for j in range(u//8+1):
            shifted = [0]*j + kept + [0]*(u+1-j-len(kept))
            # Compare the conditional translations at a common denominator.
            diff = sum(abs(w*a-den*b) for a, b in zip(weights, shifted, strict=True))
            assert diff <= 2*w*((den-w) + j*m)
            shifts += 1
    return shifts


def check_labels():
    specs = tests = 0
    # On two hidden slots, every truth table on the diagonal positive words.
    words = tuple(product(range(3), repeat=2))
    states = tuple(product(range(4), repeat=2))
    legal = {z: [i for i, v in enumerate(words) if all(d != e for d, e in zip(v, z))]
             for z in states}
    for label in range(1 << len(words)):
        def values(z):
            return {(label >> i) & 1 for i in legal[z]}
        common = {0, 1}
        for z in product(range(3), repeat=2):
            common &= values(z)
        bit = int(0 not in common)
        for z in states:
            assert bit in values(z)
            tests += 1
        specs += 1
    return specs, tests


if __name__ == "__main__":
    print("address flips, digit cases", *check_slots())
    print("translated laws", check_counts())
    print("hidden labels, checks", *check_labels())
