"""Exact ordered rank arrays, insertion errors, and independent slot counts."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial, perm, prod
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-order-peak"))
from gaps import ordinary


def tuples(m, i):
    for ends in combinations(range(1, m+1), i):
        yield tuple(y-x for x, y in zip((0,)+ends, ends))


def merge(prev, a, j):
    # Unnormalized difference in (35). Indices start at zero.
    left = list(a)
    n = left.pop(j)
    right = left.copy()
    if j:
        left[j-1] += n
    if j == len(right):
        return prev[tuple(left)]
    right[j] += n
    return prev[tuple(left)]-prev[tuple(right)]


def eligible(a, k):
    for d in range(min(k, len(a))):
        for x in combinations(range(len(a)), d):
            if sum(a)-sum(a[j] for j in x) <= 1 << (k-d):
                yield x


def rank_value(laws, m, a, x):
    # All marked and unmarked centers get distinct ordered ranks. The
    # physical weight looks only at ranks indexed by x. No merge recursion.
    total = 0
    law = laws[len(x)]
    for row in combinations(range(m), len(a)):
        weight = law.get(tuple(row[j] for j in x), 0)
        if not weight:
            continue
        ways, used = 1, 0
        for size, r in zip(reversed(a), reversed(row)):
            ways *= perm(max(m-1-r-used, 0), size-1)
            used += size
        total += weight*ways
    return Q(total, perm(m, sum(a)))


def moments(prev, law, m, i, width):
    tests = 0
    for row in combinations(range(m), i-1):
        bounds = (-1,)+row+(m,)
        for j in range(i):
            for exp in range(width):
                total = sum((law.get(row[:j]+(x,)+row[j:], 0)-prev.get(row, 0))*x**exp
                            for x in range(bounds[j]+1, bounds[j+1]))
                assert total == 0
                tests += 1
    return tests


def build(m, k, top, check=False):
    assert m >= (2 << k)-1
    prev = {(): Q(1)}
    laws = [{(): 1}]
    counts = Counter()
    errors = Counter()
    first = None
    rng = Random(405)
    for i in range(1, top+1):
        table = {}
        poly = {}
        for a in tuples(m, i):
            counts["tuples"] += 1
            choices = list(eligible(a, k))
            # For every eligible set and every omitted group try the
            # one-step rule. This tests equality even for distinct choices
            # with no shared omission.
            allowed = {j for j in range(i) if any(j not in x for x in choices)}
            values = {merge(prev, a, j)/a[j] for j in allowed}
            counts["multiple"] += len(choices) >= 2
            if choices:
                assert len(values) == 1
                d = values.pop()
            else:
                d = Q(0)
            table[a] = d
            assert abs(d)*prod(a) <= 2**i
            if check and (m <= 8 or rng.randrange(90) == 0):
                for x in choices:
                    assert d == rank_value(laws, m, a, x)
                    counts["partial"] += 1
            if d:
                alpha = (m-sum(a),)+tuple(v-1 for v in a)
                coeff = d*factorial(m)/prod(map(factorial, alpha))
                assert coeff.denominator == 1
                poly[alpha] = int(coeff)
            for j, size in enumerate(a):
                if size != 1:
                    continue
                e = d-merge(prev, a, j)
                counts["units"] += 1
                if e:
                    assert i > k and not choices
                    assert prod(a)*i**k >= 1 << (k*(k+1)//2)
                    assert abs(e)*(1 << (k*(k+1)//2)) <= (2**i)*i**k
                    errors[i] += 1
                    if first is None:
                        first = (a, j, str(e))
        if i <= k or m <= 8:
            law = ordinary(poly)
            assert all(row[0] >= (1 << max(k-i+1, 1))-1 for row in law)
            if check and i <= k:
                counts["moments"] += moments(laws[i-1], law, m, i, 1 << (k-i+1))
            laws.append(law)
            if check and m <= 8:
                for a, value in table.items():
                    assert value == rank_value(laws, m, a, tuple(range(i)))
                    counts["inverted"] += 1
        prev = table
    if check:
        assert first is not None
        print(m, k, dict(counts), "errors", dict(errors), "first", first)
    return laws


if __name__ == "__main__":
    for m, k in ((7, 2), (8, 2), (15, 3)):
        build(m, k, m, check=True)
