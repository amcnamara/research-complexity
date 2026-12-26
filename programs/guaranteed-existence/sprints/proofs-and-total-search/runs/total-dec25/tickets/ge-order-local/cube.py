"""Exact enumeration of the comparison projection, correction and deletion."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-order-completions"))
from completions import bits, character, covered, walsh


def subsets(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub-1) & mask


def check(m, k, last):
    h = last << (k-1)
    V = tuple(range(m))
    index = bits(m)
    n = 1 << len(index)
    scale = factorial(m)
    # On these parameters no free tuple has size sum <= h.
    assert all(i*((last << (k-i))+1) > h for i in range(1, k+1))
    fixed = covered(m, k, last)
    rows = [character(((i, j) for j in V if j != i), index) for i in V]
    local = sum(index[e] for e in combinations(range(h), 2))
    uniform_local = {}
    weights = [0]*n
    for pos in permutations(V):
        x = sum(edge for (i, j), edge in index.items() if pos[i] > pos[j])
        weights[x] += 1
        z = x & local
        uniform_local[z] = uniform_local.get(z, 0)+1
    walsh(weights)
    delta = {x: value-weights[x] for x, value in fixed.items() if value != weights[x]}
    for x, value in fixed.items():
        weights[x] = value
    assert all(x & ~local for x in delta)

    # All character moments are in units of 1/m!. For each v compute
    # 2^(m-1) times each source intersection, without assuming (20).
    patch = {}
    changed = universals = active = corrections = 0
    for v, (row, losses) in enumerate(rows):
        signs = [(j, (-1)**((j & losses).bit_count())) for j in subsets(row)]
        outside = [r & ~row for u, (r, _) in enumerate(rows) if v != u]
        for f in subsets(n-1-row):
            small = f == 0 if k == 1 else any(f & ~r == 0 for r in outside)
            value = sum(sign*weights[f | j] for j, sign in signs)
            if small:
                assert value == 0
                continue
            # Verify the restriction on J used for the projected difference.
            if v == 0:
                for j, _ in signs:
                    if (f | j) in delta:
                        active += 1
                        assert j.bit_count() <= k
                        if any(f & r == r for r in outside):
                            universals += 1
            if any(f & r == r for r in outside):
                continue
            corrections += 1
            target = f | row
            assert target not in patch and target not in fixed
            if value:
                patch[target] = -value*(-1)**losses.bit_count()
                changed += 1
    assert changed
    print("m, assignments, cover moments, corrections, changes", m, n,
          len(fixed), corrections, changed)
    print("projected source terms, universal among them for v=0", active, universals)

    # Invert both tables and perform literal source deletion on every input.
    # Symmetry lets us use a fixed h-set, retaining every orientation on it.
    first = weights.copy()
    for mask, value in patch.items():
        weights[mask] += value
    assert all(weights[x] == value for x, value in fixed.items())
    for stage, table in enumerate((first, weights)):
        walsh(table)
        before, after = {}, {}
        cycle = 0
        pairs, loss = character(((0, 1), (1, 2), (2, 0)), index)
        for x, value in enumerate(table):
            z = x & local
            before[z] = before.get(z, 0)+value
            if any(x & r == l for r, l in rows):
                continue
            after[z] = after.get(z, 0)+value
            if x & pairs == loss:
                cycle += value
        assert sum(after.values()) == n*scale
        assert all(before[z] == n*uniform_local.get(z, 0) for z in subsets(local))
        mismatches = sum(after.get(z, 0) != before[z] for z in subsets(local))
        if stage:
            assert mismatches == 0 and cycle == 0
        print("stage, changed local atoms, triangle after deletion", stage,
              mismatches, Q(cycle, n*scale))


if __name__ == "__main__":
    check(5, 1, 3)
    check(6, 1, 3)
    check(7, 2, 2)
