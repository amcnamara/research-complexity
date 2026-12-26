"""Exact finite adverse checks for sparse.md. The examples are separate from K3."""
from fractions import Fraction as F
from itertools import product
from math import ceil


def subsets(n):
    return range(1 << n)


def contains(x, s):
    return (x & s) == s


def product_mass(n, p):
    return tuple(p**x.bit_count() * (1 - p)**(n - x.bit_count()) for x in subsets(n))


def promotion():
    # Every saturated schedule on three bits, with larger illustrative error
    # allowances to ensure nonempty promotions. Record first sets by size.
    n = 3
    cube = subsets(n)
    up = [frozenset(x for x in cube if contains(x, s)) for s in cube]
    bits = {frozenset().union(*(up[x] for x in cube if contains(b, 1 << x)))
            for b in subsets(len(cube))}
    checked = changed = long = 0
    for p, base in product((F(1, 2), F(3, 4), F(7, 8)), (F(1, 2), F(3, 4))):
        mass = product_mass(n, p)
        eps = [base / 4**j for j in range(n + 1)]

        def schedules(bit, path):
            extend = False
            for s in cube:
                if s in bit:
                    continue
                fail = sum(mass[y] for y in cube if (s | y) not in bit)
                if fail < eps[s.bit_count()]:
                    extend = True
                    yield from schedules(bit | up[s], path + [(s, bit)])
            if not extend:
                yield path

        for bit in bits:
            for path in schedules(bit, []):
                if not path:
                    continue
                checked += 1
                long += len(path) > 1
                gains = [F(0)] * (n + 1)
                paid = [F(0)] * (n + 1)

                def first(x):
                    return next(((s, old) for s, old in path if contains(x, s)), None)

                for x, y in product(cube, repeat=2):
                    joint = mass[x] * mass[y]
                    u = x | y
                    whole, left = first(u), first(x)
                    if left and u not in left[1]:
                        paid[left[0].bit_count()] += joint
                    if whole and u not in bit:
                        assert u not in whole[1]
                        gains[whole[0].bit_count()] += joint
                        if contains(x, whole[0]):
                            assert left == whole
                        changed += left is not None and left != whole
                for j, (g, charged) in enumerate(zip(gains, paid)):
                    assert g / 2**j <= charged <= eps[j]
    assert changed and long
    return checked, long, changed


def partial():
    # Uniform law on each nonempty family, all cutoffs. Compare actual
    # lost mass to the force-and-count estimate with exact containment.
    n = 3
    cube = subsets(n)
    count = swaps = lost = 0
    for mask in range(1, 1 << len(cube)):
        family = [t for t in cube if contains(mask, 1 << t)]
        b = max(t.bit_count() for t in family)
        for c in range(1, b + 1):
            containment = {a: F(sum(contains(t, a) for t in family), len(family))
                           for a in cube if a.bit_count() <= c}
            worst = max(v for a, v in containment.items() if a.bit_count() == c)
            for p in (F(1, 4), F(3, 4)):
                count += 1
                fail = F(0)
                for x, weight in enumerate(product_mass(n, p)):
                    kept = []
                    for t in family:
                        options = [s for s in family if contains(x | t, s)
                                   and (s & t).bit_count() <= c]
                        if not options:
                            fail += weight / len(family)
                            lost += 1
                            continue
                        s = options[0]
                        swaps += t != s
                        kept.append(t & s)
                        assert contains(x | (t & s), s)
                    if 2 * len(kept) >= len(family):
                        for a, bound in containment.items():
                            assert sum(contains(s, a) for s in kept) <= 2 * bound * len(kept)
                assert fail <= (2/p)**b * worst
    assert lost and swaps
    return count, swaps, lost


def dilution():
    # Independent copies are used only to prove a probability inequality.
    cases = padded = strict = 0
    for i in range(1, 121):
        a = F(i, 120)
        for v in (F(1, 2), F(3, 4), F(1)):
            k = ceil(1 / (4*a))
            assert 1 / (k*a*v) <= 8
            for j in range(121):
                b = F(j, 120)
                err = F(1, 64)
                if 1 - (1 - b)**k < 1 - err:
                    continue
                assert k*b >= 1 - err and b >= a - err
                if k > 1:
                    assert k*a <= F(1, 2) and b >= a
                    padded += 1
                strict += a > b
                cases += 1
    return cases, padded, strict


if __name__ == "__main__":
    print("schedules, multistep, changed first sets", promotion())
    print("families with cutoffs, swaps, lost occurrences", partial())
    print("hit bounds, padded, needing slack", dilution())
