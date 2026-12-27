"""Exhaust the one-row couplings of a finite adaptive two-level example."""
from fractions import Fraction
from functools import reduce
from itertools import product
from operator import xor


def evaluate(h, earlier, rows):
    # One selected true branch for each true entry. The second query
    # depends on the first entry, and the older equation sees this block.
    witness = set()
    a = 0
    for j, row in enumerate(rows):
        if row == (h ^ earlier[j % 2]):
            a = 1
            witness.add(j)
            break
    b = 0
    for j, row in enumerate(rows):
        if row == 2 + (a ^ earlier[j % 2]):
            b = 1
            witness.add(j)
            break
    old = (earlier[0] ^ earlier[1]) == a
    goal = a + 2 * b
    need = reduce(xor, rows, goal)
    return goal, old, need, witness


def test_small():
    total = changed = flips = old_flips = replay_fail = 0
    max_error = Fraction()
    for h, u, v in product(range(2), repeat=3):
        table = {rows: evaluate(h, (u, v), rows) for rows in product(range(4), repeat=4)}
        prior = sum(t[1] for t in table.values())
        good = sum(t[1] and t[2] == 0 for t in table.values())
        trials = actual = frozen = first = last = errors = 0
        for rows, (target, old, need, w) in table.items():
            for j in range(4):
                for mask in range(4):
                    new = rows[:j] + (rows[j] ^ mask,) + rows[j+1:]
                    after, past, remaining, w2 = table[new]
                    assert (rows[j] ^ mask) ^ mask == rows[j]
                    trials += 1
                    first += j in w
                    last += j in w2
                    fresh = past and remaining == 0
                    locked = old and mask == need
                    frozen += locked
                    actual += fresh
                    errors += fresh != locked
                    if target != after:
                        changed += 1
                        assert j in w or j in w2
                        # Counting only old witnesses would miss changes.
                        replay_fail += j not in w
                    else:
                        assert fresh == locked
                    flips += fresh != locked
                    old_flips += old != past
        assert trials == 16*len(table)
        assert actual == 16*good and frozen == 4*prior
        assert first == last
        assert abs(actual-frozen) <= errors <= first+last
        max_error = max(max_error, Fraction(abs(actual-frozen), trials))
        total += trials
    assert min(replay_fail, old_flips, flips, changed) > 0
    print("trials", total, "table changes", changed, "new-side only", replay_fail,
          "older equation changes", old_flips, "test differences", flips,
          "max discrepancy", max_error)


def test_budgets():
    assert Fraction(16, 2**11-1) < Fraction(1, 100)
    spend = 0
    normalized = 0
    for k in range(1, 1025):
        spend += 2**(2*k+2)*2**k
        assert spend < 2**(3*k+3)
        assert Fraction(2*spend, 2**(16*k)) <= Fraction(1, 2**(13*k-4))
        if k & (k-1) == 0:
            normalized += k
            assert normalized == 2*k-1
    for n in range(6, 1025):
        assert 9*(3*n+2) < 8*2**n
    for r in range(20, 82):
        b = 2**r
        # The shorter summary variant uses floor(k^(1/4)) bits per scale.
        cost = sum(fourth_root(2**j) for j in range(3*r+1))
        assert cost <= b//4
        assert 2-b//2 < -2*r
    print("level and binary budgets through 1024, unary block exponents 20..81")


def fourth_root(n):
    from math import isqrt
    return isqrt(isqrt(n))


def check_first():
    # Test the change of formula against joint through-bound truth using
    # a sample increasing polynomial instead of a compiled fill length.
    def scale(a, t):
        k = 1
        while k < a**4 or 2**k < t:
            k *= 2
        assert k >= a**4 and 2**k >= t
        if k//2 >= a**4:
            assert 2**(k//2) < t and 2**k < t*t
        return k

    def mark(a, t):
        return (2**scale(a, t) + 2)**3

    trials = 0
    for a in (1, 2, 3):
        for bits in product((0, 1), repeat=9):
            times = [i for i, x in enumerate(bits) if x]
            b = [mark(a, min(times))] if times else []
            last = -1
            for n in range(len(bits)+2):
                seen = [i for i in times if i <= n]
                f = mark(a, min(seen))+n-min(seen) if seen else n
                assert f > last
                assert bool(seen) == any(m <= f for m in b)
                last = f
                trials += 1
    for a in (1, 2):
        for k in (1, 2, 4, 8, 16, 32, 64):
            for t in (2**k-1, 2**k, 2**k+1):
                scale(a, t)
    print("inclusive cutoffs", trials, "and dyadic transitions", 42)


if __name__ == "__main__":
    test_small()
    test_budgets()
    check_first()
