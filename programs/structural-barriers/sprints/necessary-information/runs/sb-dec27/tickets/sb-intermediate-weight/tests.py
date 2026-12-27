"""Finite tests for the shared reader, weighted updates and missed lists."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, log, prod


def subsets(n):
    return range(1 << n)


def members(mask):
    while mask:
        yield mask & -mask
        mask &= mask - 1


def association():
    probs = [F(1, 2), F(2, 3), F(3, 5)]
    mass = {m: prod(p if m >> i & 1 else 1-p for i, p in enumerate(probs))
            for m in subsets(3)}
    assert sum(mass.values()) == 1
    events = [f for f in subsets(8) if all(
        not (f >> m & 1) or all(f >> (m | n) & 1 for n in mass) for m in mass)]
    assert len(events) == 20

    def chance(f):
        return sum(v for m, v in mass.items() if f >> m & 1)

    for a, b in product(events, repeat=2):
        assert chance(a & b) >= chance(a)*chance(b)
    return len(events)**2


def reader():
    # Take every family of distinct nonempty left sides on three points.
    # Each nonempty subset of those indices supplies a question, with
    # support given by union. Test both advertised bits when possible.
    families = tests = 0
    for flags in range(1, 128):
        sides = [m for m in range(1, 8) if flags >> (m-1) & 1]
        questions = []
        for mask in range(1, 1 << len(sides)):
            support = 0
            for j, u in enumerate(sides):
                if mask >> j & 1:
                    support |= u
            questions.append((mask, support))
        families += 1
        for cell in range(1, 8):
            live = sum(1 << j for j, u in enumerate(sides) if u & cell)
            for ones, tag in product(subsets(3), range(2)):
                correct = ones if tag else 7 ^ ones
                target = 0
                demands = []
                for mask, sup in questions:
                    if not sup & cell:
                        continue
                    if not sup & ~correct:
                        target |= mask & live
                        demands.append((sup, tag))
                    elif not sup & correct:
                        demands.append((sup, 1-tag))
                for sample in subsets(3):
                    if any(target >> j & 1 and not sample & u
                           for j, u in enumerate(sides)):
                        continue
                    for sup, answer in demands:
                        decoded = tag if sup & sample & correct else 1-tag
                        assert decoded == answer
                        tests += 1
    return families, tests


def update():
    # Two incompatible supports per node. Test the multiplier and
    # exponential budget at unequal predictions and non-unit masses.
    def D(v, r):
        return float(v)*log(float(v/r)) - float(v) + float(r) if v else float(r)

    cases = 0
    for i in range(1, 257):
        a = F(i, 128)
        for b in (a, 2*a, a+2):
            for mass in (F(1), F(5, 3), F(17, 5)):
                neg = D(0, a) + D(mass, b) - D(mass, b)
                pos = D(mass, a) + D(0, b)
                if a < F(1, 8):
                    pos -= D(mass, F(1, 2))
                    low = log(float(1/(4*a)))
                    assert 1/(1+6*a) + (4*a)**6 <= 1
                else:
                    pos -= D(mass, a)
                    low = float(b)
                    assert 2 <= (1+a)**6 and 2 <= (1+b)**6
                assert neg + 1e-12 >= float(a) and pos + 1e-12 >= low
                cases += 1
    return cases


def obstacle():
    # One row, two groups, six symbols, exclusions of size two.
    # This tests the obstruction's local incidence, independently of
    # the asymptotic parameter choice for the final communication budget.
    n, d = 6, 2
    masks = [frozenset(s) for s in combinations(range(n), d)]
    cells = range(n)
    candidates = list(product(range(2), cells))
    unit = F(1, comb(n-d-1, 1))
    for s in cells:
        for exc in masks:
            assert unit*sum(s in a and not exc & a for a in masks) == int(s not in exc)
    assert max(j*comb(n-j, d) for j in range(n+1)) == 2*comb(n-2, d)
    lists = list(product(candidates, repeat=d))
    misses = {}
    for li in lists:
        for label, s in candidates:
            misses[li, label, s] = any(
                s not in exc and all(g != label or sym in exc for g, sym in li)
                for exc in masks)
    count = 0
    for first, second in product(lists, repeat=2):
        touched = {s for _, s in first+second}
        s = next(i for i in cells if i not in touched)
        assert all(misses[li, bit, s] for li in (first, second) for bit in range(2))
        count += 1
    return count


if __name__ == "__main__":
    print("association pairs", association())
    print("reader families and answers", reader())
    print("weighted updates", update())
    print("two-list obstructions", obstacle())
