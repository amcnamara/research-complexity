"""Independent integer checks for the occupied-label bound. No third-party modules."""
from itertools import combinations, combinations_with_replacement, product
from collections import defaultdict
from functools import reduce
from operator import xor


def parity(n):
    return n.bit_count() & 1


def apply(p, state):
    a, b, sign = p
    return state ^ a, sign * (-1)**parity(b & state)


def exact(labels):
    # Evaluate the real vector on the Boolean cube with at least one mark per site.
    # Return the number of occupied slots, or zero if the norm fails.
    states = [({0: 1}, 1)]
    occupied = {0}
    for site in labels:
        occupied = {a ^ z for a, b, s in site for z in occupied}
        new = []
        for size in range(1, len(site)+1):
            for choices in combinations(site, size):
                for vector, want in states:
                    out = defaultdict(int)
                    for z, v in vector.items():
                        for p in choices:
                            j, sign = apply(p, z)
                            out[j] += sign * v
                    # The unused suffix can be fixed to one unit per site.
                    if sum(y*y for y in out.values()) != want*size:
                        return 0
                    new.append((out, want*size))
        states = new
    return len(occupied)


def no_bad_collision(labels, full=False):
    # Test all endpoint differences and the swap equations over F2.
    differences = []
    for site in labels:
        if len({(a, b) for a, b, s in site}) != len(site):
            return False
        differences.append({(a ^ c, b ^ d) for a, b, _ in site for c, d, _ in site})
    for ds in product(*differences):
        if not any(a or b for a, b in ds):
            continue
        if reduce(xor, (a for a, b in ds)) or (full and reduce(xor, (b for a, b in ds))):
            continue
        prefix = 0
        suffix = reduce(xor, (b for a, b in ds))
        for a, b in ds:
            suffix ^= b
            if parity((prefix & b) ^ (suffix & a)):
                break
            prefix ^= a
        else:
            return False
    return True


def basis_tests():
    tested = passed = 0
    for k, q, n in [(1, 2, 4), (1, 3, 2), (2, 3, 2)]:
        # Zero first letter, then unordered remaining labels including repeats.
        options = [(a, b, 1) for a in range(1 << k) for b in range(1 << k)]
        sets = [[options[0], *l] for l in combinations_with_replacement(options, q-1)]
        for labels in product(sets, repeat=n):
            m = exact(labels)
            assert bool(m) == no_bad_collision(labels)
            tested += 1
            if m:
                passed += 1
                assert no_bad_collision(labels, full=True)
                assert m*m >= 2**min(n+2, q-2)
    return tested, passed


def clifford(q):
    # Realification bit is bit 0. i*X acts as a flip with i, i*Y as -Z then flip.
    out = [(0, 0, 1)]
    for i in range(1, q//2+1):
        lower_z = (1 << i) - 2
        out.extend([((1 << i) | 1, lower_z | 1, 1), (1 << i, lower_z | (1 << i), -1)])
    return out[:q]


def upper():
    pairs = 0
    for q in range(2, 19):
        labels = clifford(q)
        for u, v in combinations(labels, 2):
            a, b = u[0] ^ v[0], u[1] ^ v[1]
            assert parity(a & b) == 1  # Relative product skew.
            pairs += 1
        reach = {0}
        for _ in range(q):
            reach = {z ^ a for z in reach for a, b, s in labels}
        assert len(reach)**2 >= 2**(q-2)
        if q <= 4:
            assert exact([labels]*q) == len(reach)
        if q <= 5:
            assert no_bad_collision([labels]*q)
    # Distinct shifts are necessary at the first site.
    assert not exact([[(0, 0, 1), (0, 1, 1)]])
    return pairs


def rank(rows):
    piv = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in piv:
                piv[i] = x
                break
            x ^= piv[i]
    return len(piv)


def duals():
    # A sum of nonzero evaluation rows equaling the constant row gives a
    # separating functional on adjoining the evaluation at zero.
    checked = 0
    for r in range(2, 6):
        features = []
        for x in range(1 << r):
            bits = [(x >> j) & 1 for j in range(r)]
            f = [1, *bits, *(a*b for a, b in combinations(bits, 2))]
            features.append(sum(y << j for j, y in enumerate(f)))
        universe = range(1, 1 << r)
        # Keep the largest test bounded by restricting the first few labels.
        anchor = [0] if r < 5 else [0, 1, 2, 3, 4]
        for rest in combinations(range(anchor[-1]+1, len(universe)+1), r+3-len(anchor)):
            vs = anchor + list(rest)
            rows = [features[x ^ y] for x, y in combinations(vs, 2)]
            assert rank(rows) == rank([1, *rows])
            checked += 1
    return checked


def tree():
    # Three binary leaves, arbitrary linear maps to a two-bit output and
    # arbitrary cross coefficients on the three pairs of leaves. Compare
    # direct norms with the collision polynomial, with or without erasures.
    valid = total = 0
    pairs = list(combinations(range(3), 2))
    for shifts in product(range(4), repeat=3):
        for coeff in product(range(2), repeat=3):
            def sign(y):
                return (-1)**sum(y[i]*y[j]*c for (i, j), c in zip(pairs, coeff))

            def label(y):
                return reduce(xor, (a*b for a, b in zip(y, shifts)))

            def good():
                for grid in product([(0,), (1,), (0, 1)], repeat=3):
                    v = [0]*4
                    for y in product(*grid):
                        v[label(y)] += sign(y)
                    if sum(x*x for x in v) != reduce(lambda a, x: a*len(x), grid, 1):
                        return False
                return True

            def collision(d):
                if label(d) or not any(d):
                    return False
                parity_bits = [0]*3
                for (i, j), c in zip(pairs, coeff):
                    if d[i] and d[j]:
                        parity_bits[i] ^= c
                        parity_bits[j] ^= c
                return not any(parity_bits)

            ok = good()
            assert ok == (not any(collision(d) for d in product(range(2), repeat=3)))
            valid += ok
            total += 1
    return total, valid


if __name__ == "__main__":
    print("binary merge tests and successes", tree())
    print("basis cases, valid cases", basis_tests())
    print("skew pairs", upper(), "dual spans", duals())
