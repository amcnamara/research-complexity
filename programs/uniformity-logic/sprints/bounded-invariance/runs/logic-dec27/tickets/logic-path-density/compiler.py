"""Two fixed queries per suffix. Run python3 -B compiler.py for controls."""
from collections import Counter
from dataclasses import dataclass
from itertools import permutations
from math import factorial
from pathlib import Path
import sys
from typing import Callable

from generators import degree, perm

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "logic-path"))
from encoding import control, read_word, relabel, suffix_size, write_word

path = control["path"]


@dataclass(frozen=True)
class Plan:
    vertices: int
    slots: int
    pair: Callable


def simple(u):
    assert u >= 2
    total = 1 << (u*u)
    k = suffix_size(total)
    d = degree(u)
    assert d <= u < k

    def pair(index):
        g, gen = divmod(index, d)
        assert 0 <= g < total
        return g, relabel(u, g, perm(u, gen))

    return Plan(k+3, total*d, pair)


def queries(v, arcs, layout=simple):
    """Recover both queries before consulting the table. No queries on invalid input."""
    rank = read_word(v, arcs)
    if rank is None:
        return None
    for u in range(2, v):
        plan = layout(u)
        if plan.vertices > v:
            break
        if plan.vertices == v:
            assert plan.slots <= factorial(v-2)
            g, h = plan.pair(rank % plan.slots)
            return u, g, h
    return None


def evaluate(v, arcs, table, layout=simple):
    result = queries(v, arcs, layout)
    if result is None:
        return False
    u, g, h = result
    return table(u, g) != table(u, h)


def orbit_checks(u):
    """Use integer multiplicities of actual suffixes, with no extra random choices."""
    plan = simple(u)
    total = 1 << (u*u)
    cap = factorial(plan.vertices-2)
    copies, remainder = divmod(cap, plan.slots)
    perms = list(permutations(range(u)))
    unseen = set(range(total))
    checked = 0
    extrema = None
    max_spread = -1
    singles = 0
    while unseen:
        first = min(unseen)
        orbit = {relabel(u, first, p) for p in perms}
        unseen.difference_update(orbit)
        edges = Counter()
        weights = Counter()
        for g in orbit:
            for gen in range(degree(u)):
                ix = g*degree(u)+gen
                x, y = plan.pair(ix)
                assert g == x and y in orbit
                if x != y:
                    multiplicity = copies + (ix < remainder)
                    edges[x, y] += multiplicity
                    weights[x] += multiplicity
                    weights[y] += multiplicity
        if len(orbit) > 1:
            low = min(weights[g] for g in orbit)
            high = max(weights[g] for g in orbit)
            assert low >= copies and high*total <= 4*cap
            singles += len(orbit)
            if high-low > max_spread:
                max_spread = high-low
                extrema = first, len(orbit), low, high
        else:
            assert not weights
        if u <= 3:
            for bits in range(1 << len(orbit)):
                chosen = {x for j, x in enumerate(sorted(orbit)) if (bits >> j) & 1}
                minority = min(len(chosen), len(orbit)-len(chosen))
                cut = sum(w for (x, y), w in edges.items() if (x in chosen) != (y in chosen))
                assert (cut > 0) == (minority > 0)
                assert cut*total <= 4*cap*minority
                # A connected orbit already gives this finite-size lower bound.
                assert cut*len(orbit) >= copies*minority
                checked += 1
    print(f"u={u}, {singles} singleton flips, greatest spread (first, size, low, high)"
          f" {extrema} of {cap} suffixes, {checked} orbit tables")


def main():
    for u in (2, 3):
        plan = simple(u)
        v = plan.vertices
        observed = Counter()
        for rank, tail in enumerate(permutations(range(3, v+1))):
            word = (1, 2)+tail
            assert word == write_word(v, rank)
            got = queries(v, path(word))
            assert got == (u, *plan.pair(rank % plan.slots))
            observed[rank % plan.slots] += 1
            assert queries(v, path((2, 1)+tail)) is None
        assert len(observed) == plan.slots
        assert max(observed.values()) - min(observed.values()) <= 1
    for arcs in ([(1, 2), (3, 4), (4, 3), (5, 6), (6, 7), (7, 5)],
                 [(1, 2), (2, 3), (2, 4), (4, 5), (5, 6), (6, 7)],
                 [(i, i+1) for i in range(1, 7)]+[(7, 7)]):
        assert queries(7, arcs) is None
    for v in range(13):
        assert (queries(v, path(range(1, v+1))) is not None) == (v in {7, 9, 12})
    v = simple(2).vertices
    accepts = changes = conditional = 0
    for word in permutations(range(1, v+1)):
        def flip(u, g):
            assert u == 2
            return g == 1
        swapped = tuple(3-x if x <= 2 else x for x in word)
        value = evaluate(v, path(word), flip)
        accepts += value
        changes += value != evaluate(v, path(swapped), flip)
        if word[:2] == (1, 2):
            conditional += value
        else:
            assert not value
    assert 0 < conditional == accepts and changes == 2*accepts
    print(f"u=2 flip at 1: prefix {conditional}/{factorial(v-2)}, "
          f"accept {accepts}/{factorial(v)}, swap {changes}/{factorial(v)}")
    for u in (2, 3, 4):
        orbit_checks(u)
    sizes = [simple(u).vertices for u in range(2, 72)]
    assert all(b >= a+2 for a, b in zip(sizes, sizes[1:]))


if __name__ == "__main__":
    main()
