"""Exact finite checks of the structural implications in this directory."""
from itertools import combinations, permutations, product
from math import gcd


def pair(i, j):
    return min(i, j), max(i, j)


def check_swaps():
    """Check the two groups by direct subtraction on all six-slot permutations."""
    bits = range(4)
    slots = tuple(combinations(bits, 2))
    count = crossed = collisions = 0
    for values in permutations(range(1, len(slots) + 1)):
        v = dict(zip(slots, values))
        for h in bits:
            other = [i for i in bits if i != h]
            for signs in product((-3, 0, 2), repeat=3):
                coeff = {pair(h, i): c for i, c in zip(other, signs)}
                groups = [[], []]
                missed = 0
                for i, c in zip(other, signs):
                    if not c:
                        continue
                    a = pair(i, h)
                    # Extreme levels in the slots at i, separately for each sign.
                    b = min((e for e in slots if i in e), key=lambda e: c * v[e])
                    if a == b:
                        continue
                    assert h not in b
                    assert c * (v[a] - v[b]) >= abs(c)
                    groups[b.index(i)].append((a, b))
                    missed += abs(c)
                    crossed += 1
                targets = [b for group in groups for _, b in group]
                collisions += len(targets) > len(set(targets))
                drops = []
                for group in groups:
                    u = dict(v)
                    assert len({p for edge in group for p in edge}) == 2 * len(group)
                    for a, b in group:
                        u[a], u[b] = u[b], u[a]
                    drops.append(sum(c * (v[a] - u[a]) for a, c in coeff.items()))
                    assert drops[-1] >= sum(abs(coeff[a]) for a, _ in group)
                assert missed <= sum(drops) <= 2 * max(drops)
                count += 1
    assert collisions
    return count, crossed, collisions


def check_prefixes():
    """Two labels, two controls, two nonbaseline bits, all two-spare encodings."""
    n = 2
    controls = tuple(product(range(2), repeat=n))
    prefixes = codes = 0
    for flat in product(range(2), repeat=2 * (2 + 3)):
        # Only the columns at the active anchors contribute to spare values.
        extra_u = tuple(flat[i:i + 2] for i in (0, 2))
        extra_y = tuple(flat[i:i + 3] for i in (4, 7))
        words = {}
        for j, x, k in product(range(2), controls, range(3)):
            u = tuple(int(a == j) for a in range(2))
            y = tuple(int(a == k) for a in range(3))
            su = tuple(row[j] for row in extra_u)
            sy = tuple(row[k] for row in extra_y)
            assert all(v == sum(a*b for a, b in zip(u, row))
                       for v, row in zip(su, extra_u))
            assert all(v == sum(a*b for a, b in zip(y, row))
                       for v, row in zip(sy, extra_y))
            words[j, x, k] = u + x + y + su + sy
        assert len(set(words.values())) == 24
        codes += 1
        for sigma, j, x, h in product(product(controls, repeat=2), range(2), controls, range(2)):
            if x[:h] != sigma[j][:h]:
                continue
            def readings(k):
                z = words[j, x, k]
                return [z[2+h]*z[5+i] - sum(sigma[a][h]*z[a]*z[5+i] for a in range(2))
                        for i in range(2)]
            base = readings(0)
            for k in range(2):
                change = [a-b for a, b in zip(readings(k+1), base)]
                assert change == [(x[h]-sigma[j][h]) * int(i == k) for i in range(2)]
                prefixes += 1
    return codes, prefixes


def integer_rank(rows):
    """Rank over the rationals, using integer operations only."""
    basis = {}
    for row in rows:
        u = list(row)
        for j, v in basis.items():
            if u[j]:
                u = [v[j]*a-u[j]*b for a, b in zip(u, v)]
                common = gcd(*u)
                if common:
                    u = [x//common for x in u]
        if any(u):
            j = next(i for i, x in enumerate(u) if x)
            basis[j] = u
    return len(basis)


def check_derivatives():
    """F's lower block is A diag(1,-1) A^T. At A=0 the first derivative is zero."""
    count = singular = 0
    for t in (1, 2, 3, 40):
        if t == 40:
            assert 16*(1 + 2*t) <= t*t
            vectors = [(0,)*t, tuple(range(t)), (2,)*t]
        else:
            vectors = list(product(range(3), repeat=t))
        for a in vectors:
            # The two columns of A coincide, so the Gram difference vanishes.
            pairs = list(combinations(range(t), 2)) + [(i, i) for i in range(t)]
            def derivative(z):
                return [[sign * (int(i == k)*z[j] + int(j == k)*z[i])
                         for sign in (1, -1) for k in range(t)] for i, j in pairs]
            jac = derivative(a)
            j = integer_rank(jac)
            if any(a):
                assert j == t
                # The t common-column directions span the kernel. Their
                # polarized second Gram differences vanish in every entry.
                for row in jac:
                    assert all(row[i]+row[i+t] == 0 for i in range(t))
                augmented = j
            else:
                assert j == 0
                # All 1-minors now occur. Each diagonal supplies both
                # coordinate gradients, of opposite nonzero scalar signs.
                rows = []
                for i in range(t):
                    for sign in (1, -1):
                        rows.append([2*sign*int(i == k and sign == s)
                                     for s in (1, -1) for k in range(t)])
                augmented = integer_rank(rows)
                assert augmented == 2*t
                singular += 1
            assert 4*augmented >= 2*t
            count += 1
    return count, singular


def check_isolated_roots():
    """Divided differences for the two rotated quadratic equations."""
    # Use the grid intersections of the two quadratics below, in rotated coordinates.
    roots = [(x, y) for x, y in product(range(-4, 5), repeat=2)
             if (x+y)**2 == 4 and (x-y)**2 == 4]
    assert len(roots) == 4
    count = 0
    for a, b in roots:
        for x, y in roots:
            m, n = x+a+2*y, 2*a+y+b
            p, q = x+a-2*y, -2*a+y+b
            assert m*(x-a)+n*(y-b) == (x+y)**2-(a+b)**2
            assert p*(x-a)+q*(y-b) == (x-y)**2-(a-b)**2
            assert bool(m*q-p*n) == ((a, b) == (x, y))
            count += 1
    return count


if __name__ == "__main__":
    print("permutation/center/coefficients, crossings, collisions", check_swaps())
    print("two-bank encodings, signed prefix checks", check_prefixes())
    print("derivative checks, singular cases", check_derivatives())
    print("divided-difference entries", check_isolated_roots())
