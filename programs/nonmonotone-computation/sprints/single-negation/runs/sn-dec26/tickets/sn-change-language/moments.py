"""Exact low-order tests for the marker-only moment estimate.

The parameters are too small for the asymptotic inequality. Test each
combinatorial and probability identity used before taking that limit.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import prod


def powerset(items):
    items = tuple(items)
    for k in range(len(items)+1):
        yield from combinations(items, k)


def seen(term):
    return frozenset(i for i, v in term)


def history_cost(terms):
    old = frozenset()
    charge = touches = 0
    for term in terms:
        charge += len(term & old)
        touches += bool(seen(term) & seen(old))
        old |= term
    return touches, charge


def check_fourth():
    q = 7
    # Degree below five with evaluation zero fixed to three. Use only
    # four additional points in a given centered moment.
    ys = [tuple((3 + a*i + b*i*i + c*i**3 + d*i**4) % q for i in range(1, q))
          for a, b, c, d in product(range(q), repeat=4)]
    n = len(ys)
    for points in combinations(range(q-1), 4):
        assert len({tuple(y[i] for i in points) for y in ys}) == n == q**4
    terms = [frozenset(zip(positions, values))
             for size in (1, 2) for positions in combinations(range(4), size)
             for values in product((0, 1), repeat=size)]
    bits = {(i, v): sum(1 << j for j, y in enumerate(ys) if y[i] == v)
            for i in range(4) for v in range(2)}
    full = (1 << n) - 1
    # Cache every product expectation for reuse in the expansion.
    uncentered = {}
    conflicts = 0
    for size in range(5):
        for t in combinations_with_replacement(range(len(terms)), size):
            chosen = [terms[j] for j in t]
            union = frozenset().union(*chosen)
            event = full
            for label in union:
                event &= bits[label]
            total = sum(map(len, chosen))
            overlap = total - len(union)
            conflict = len(seen(union)) != len(union)
            conflicts += conflict
            expected = 0 if conflict else q**overlap
            assert event.bit_count() * q**total == n * expected
            uncentered[t] = expected

    centered = isolated = 0
    subsets = list(powerset(range(4)))
    for t in combinations_with_replacement(range(len(terms)), 4):
        xs = [terms[j] for j in t]
        value = sum((-1)**len(s) * uncentered[tuple(t[i] for i in s)] for s in subsets)
        union = frozenset().union(*xs)
        assert abs(value) <= 16 * q**(sum(map(len, xs)) - len(union))
        for i, x in enumerate(xs):
            if not any(i != j and seen(x) & seen(y) for j, y in enumerate(xs)):
                isolated += 1
                assert value == 0
                break
        centered += 1
    print("conditional products, conflicting products, fourth moments, isolated",
          len(uncentered), conflicts, centered, isolated)


def check_orders():
    patterns = [frozenset((i, 0) for i in s) for s in powerset(range(4)) if 0 < len(s) <= 3]
    checked = no_isolate = reverse_only = 0
    for xs in product(patterns, repeat=4):
        forward, a = history_cost(xs)
        backward, b = history_cost(xs[::-1])
        assert a == b == sum(map(len, xs)) - len(frozenset().union(*xs))
        if all(any(i != j and seen(x) & seen(y) for j, y in enumerate(xs))
               for i, x in enumerate(xs)):
            assert forward + backward >= 4 and max(forward, backward) >= 2
            no_isolate += 1
            reverse_only += forward < 2
        checked += 1
    # Size-three records are necessary for a center meeting three disjoint leaves.
    star = [frozenset({(i, 0)}) for i in range(3)]
    star.append(frozenset().union(*star))
    assert history_cost(star)[0] == 1 and history_cost(star[::-1])[0] == 3
    assert reverse_only
    print("order patterns, no isolates, needs reversal", checked, no_isolate, reverse_only)


def check_weights():
    # Two groups with two points each, five possible values per point.
    # A uniform choice from each group has lambda = 10 exactly.
    q = 5
    law = [frozenset(((i, v), (j, u))) for i, j, v, u in
           product((0, 1), (2, 3), range(q), range(q))]
    labels = tuple(sorted(frozenset().union(*law)))
    scale = 2*q
    for k in (0, 1, 2):
        for s in combinations(labels, k):
            assert sum(set(s) <= term for term in law) * scale**k <= len(law)
    checked = 0
    for k in range(5):
        for hist in combinations(labels, k):
            old = frozenset(hist)
            counts = Counter(i for i, v in hist)
            lhs = sum(q**len(t & old) for t in law if seen(t) & counts.keys())
            rhs = prod(1 + Fraction(q*m + q-m, scale) for m in counts.values())
            assert Fraction(lhs, len(law)) <= rhs - 1
            assert sum(counts.values()) == len(old)
            checked += 1
    print("prior label sets for weighted touch", checked)


if __name__ == "__main__":
    check_fourth()
    check_orders()
    check_weights()
