"""Finite checks for conditional counts. No numerical thresholds."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
sys.path[:0] = [str(HERE.parents[4]), str(HERE.parents[1]/"cc-marginal-selected"),
                str(HERE.parents[1]/"cc-marginal-coupling")]
from controls import g, block_pairs, table, field_size
from edge import boundary, four_bits, parity


def replacement(m, e, removed, common):
    t = len(removed)+len(common)
    if e <= t <= m-e:
        bits = [1]*(t-e)+[int(i not in removed) for i in range(e)]+[0]*(m-e-t)
        return bits, "middle"
    bits = [int(i in common) for i in range(m-e)]
    return bits, "low" if t < e else "high"


def interval(m, e, t, test, mode):
    if mode == "middle":
        fixed = sum(i < t-e for i in test)
        return fixed, fixed+sum(t-e <= i < t for i in test)
    if mode == "low":
        return 0, t
    return max(0, len(test)-(m-t)), len(test)


def subsets(n):
    return [set(j for j in range(n) if (x >> j) & 1) for x in range(1 << n)]


def check():
    events = dict(low=0, middle=0, high=0)
    for m in range(9):
        for e in range(m+1):
            common_sets = subsets(m-e)
            for removed, common in product(subsets(e), common_sets):
                t = len(removed)+len(common)
                bits, mode = replacement(m, e, removed, common)
                assert len(bits) == m-e and sum(bits) == t-len(removed)
                for test in common_sets:
                    lo, hi = interval(m, e, t, test, mode)
                    assert lo <= sum(bits[i] for i in test) <= hi and hi-lo <= e
                    events[mode] += 1
    return events


def exchange(nominal, actual, core, S):
    """Produce a word with the right counts in every true cell."""
    new = set()
    for group in sorted(set(nominal) | set(actual)):
        old = {i for i, x in enumerate(nominal) if x == group}
        true = {i for i, x in enumerate(actual) if x == group}
        outside = old-core
        assert outside == true-core
        new.update(sorted(outside)[:len(outside & S)])
        removed = sorted(old-true)
        common = sorted(old & true & core)
        left = {i for i, j in enumerate(removed) if j in S}
        right = {i for i, j in enumerate(common) if j in S}
        bits, _ = replacement(len(old & core), len(removed), left, right)
        new.update(i for i, bit in zip(common, bits) if bit)
        new.update(S & (true-old))
        assert len(true & new) == len(true & S)
    return new


def orbit():
    # Complete nominal cell removal, swapped sites, a split and a singleton.
    cases = [
        ("000111222", "001012222", {2, 3, 5, 7}),
        ("000111222", "011111222", {1, 2}),
        ("000111222", "111112222", {0, 1, 2, 3, 5}),
        ("000111111", "000112211", {3, 4, 5, 6, 7, 8}),
    ]
    checked = changed = 0
    masks = list(map(set, combinations(range(9), 3)))
    for old, actual, core in cases:
        classes = [{i for i, a in enumerate(actual) if a == c} for c in sorted(set(actual))]
        codes = [tuple(len(T & a) for T in classes) for a in masks]
        for word in subsets(9):
            new = exchange(old, actual, core, word)
            changed += int(new != word)
            loss = {}
            for a, code in zip(masks, codes):
                loss[code] = loss.get(code, 0)+g(len(a & word))-g(len(a & new))
            assert set(loss.values()) == {0}
            checked += len(loss)
    return checked, changed


def controls():
    tie = block_pairs(F(2))
    free = block_pairs(F(5, 2))
    assert table(tie)[5, 0] == 0 and min(table(free).values()) == F(1, 16)
    # The conditional allowance has room even at the near-width exponent.
    width = field_size(5)
    p, k, r = 6, 15, 5
    s = 32+8*p
    m = isqrt(16*s-1)+1
    D = ((m+1)*(s+1)*(k+m)**m)**2
    # Two cells, with nominal exterior and core counts.
    A = (k+1)**4 * (16*(k+1)**3 + k*(D+1))
    # Ratios are checked after cancelling 2^width from the tolerance.
    delta_scaled = F(1, 4*r*(r-1)*comb(k, 2))
    eps_scaled = delta_scaled/(4*(A+1))
    assert 2*(A+1)*eps_scaled < delta_scaled < (1 << 20)//8
    return parity(), boundary(), four_bits(), width, A.bit_length()


if __name__ == "__main__":
    print("conditional bounds", check())
    print("orbit comparisons, changed words", orbit())
    print("controls", controls())
