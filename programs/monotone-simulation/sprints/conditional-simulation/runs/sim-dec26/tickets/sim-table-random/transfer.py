"""Finite checks of colour sampling, copied guards, and the two union bounds."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

checks = Counter()


def subsets(universe, size):
    return map(frozenset, combinations(universe, size))


def colors(n, b, g):
    # Empty blocks and repeated colours are retained.
    indices = range(n)
    choices = list(subsets(range(b), g))
    freq = Counter()
    edges = [frozenset(range(j, j+g+1)) for j in range(n-g)]
    any_bad = one_bad = 0
    for word in product(range(b), repeat=n):
        failures = 0
        for c in choices:
            erased = frozenset(i for i in indices if word[i] in c)
            if c == choices[0]:
                freq[erased] += 1
            failures += any(edge <= erased for edge in edges)
        any_bad += failures > 0
        one_bad += failures
        checks["colorings"] += 1
        checks["strict_union"] += failures > 1
    assert any_bad <= one_bad <= b**n*len(choices)
    for size in range(n+1):
        for erased in subsets(indices, size):
            assert freq[erased] == g**size * (b-g)**(n-size)
            checks["product_law"] += 1
    assert one_bad == len(choices)*sum(v for e, v in freq.items() if any(h <= e for h in edges))


def labels(n, g):
    # Weaken the other erasure gates on purpose. Only the test at the
    # removal support must see honest flags on a feasible upper label.
    for colors in product(range(3), repeat=n):
        for bits in product(range(2), repeat=n):
            y = frozenset(i for i, a in enumerate(bits) if a)
            for gap in range(min(g, len(y))+1):
                a = len(y)-gap
                feasible = defaultdict(list)
                for sub in subsets(y, a):
                    key = sum((g+1)**colors[i] for i in sub)
                    feasible[key].append(sub)
                for candidates in feasible.values():
                    erasure = {colors[i] for i in y-candidates[0]}
                    assert len(erasure) <= g
                    assert all({colors[i] for i in y-c} == erasure for c in candidates)
                    for i in range(n):
                        if colors[i] not in erasure:
                            assert any(i in c for c in candidates) == (i in y)
                            assert any(i not in c for c in candidates) == (i not in y)
                    checks["profiles"] += 1
                    checks["ties"] += len(candidates) > 1


def guards(n, g):
    for size, a in product(range(n+1), repeat=2):
        if size > a+g:
            continue
        for y in subsets(range(n), size):
            if not y:
                continue
            c = min(y)
            for j in range(n):
                for fixed in subsets(set(range(n))-{c}, j):
                    x = y-fixed
                    assert c in x
                    extra = a+g-len(x)
                    if len(x) < a:
                        assert extra > g
                        checks["clipping"] += 1
                    else:
                        assert 0 <= extra <= g
                        assert (n-a)+len(x)+extra == n+g
                        if size == a:
                            assert not (y & fixed)
                        checks["guarded"] += 1


for n in range(3, 7):
    for b in range(2, 5):
        for g in range(1, min(b, 3)+1):
            colors(n, b, g)
    labels(n, 2)
    guards(n, 2)

# Replace e by 3 and round the exponent up. Check (9) without real logs.
for g, t, k in product(range(1, 13), range(1, 14), [2, 8, 64, 1024]):
    b = g*k*(6*k)**((g+t-1)//t)
    assert comb(b, g)*(g*k)**(g+t)*2**g <= b**(g+t)
    checks["block_budget"] += 1
for n, q, d in product(range(1, 9), (1, 5, 32), (2, 8, 32)):
    # Success ≥ 1/(2d). Use a rational upper bound on the copy count.
    k = 2*d*(n+1+q.bit_length())
    assert (1-Q(1, 2*d))**k * 2**n * q < 1
    assert Q(1, 2)**(n+1) * 2**n < 1
    checks["copies"] += 1
assert checks["ties"] and checks["strict_union"] and checks["clipping"]
print(dict(checks))
