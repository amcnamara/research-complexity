"""Selector restrictions and diagonal repair. Run with python3 -B diagonal.py."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, perm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-unary-density"))
from density import EMPTY, expand, prefix_bits, selector, signed_law, step
from shares import cube, multiply


def exposure(n, h):
    r = h-2
    return F(comb(2*r, r), 2**r * n*(n-1)*comb(n-2, r))


def marginal(h):
    # Subtract all fixed bits so we can change the unselected cuts freely.
    table = signed_law(h, h, range(1, h+1))
    values = {}
    for u, w in table.items():
        x = dict(u)
        holes = tuple(1 + sum(x[("q", v), j] for j in range(1, h-1))
                      for v in range(1, h+1))
        values[holes] = w
    assert sum(values.values()) == 1
    assert sum(map(abs, values.values())) <= 2**h-1
    for j in range(h):
        for indices in combinations(range(h), j):
            mass = Counter()
            for t, w in values.items():
                mass[tuple(t[i] for i in indices)] += w
            assert all(w == (F(1, perm(h-1, j)) if len(set(u)) == j else 0)
                       for u, w in mass.items())
            assert sum(mass.values()) == 1
    return values


def restricted_laws(n, h):
    """Actually use independent fair bits on unselected labels."""
    law = marginal(h)
    labels = set(range(1, n+1))
    for selected in permutations(sorted(labels), h):
        base = set().union(*(prefix_bits(("p", i), n, v)
                             for i, v in enumerate(selected)))
        outside = [(("q", v), j) for v in sorted(labels-set(selected))
                   for j in range(1, h-1)]
        for word in product(range(2), repeat=len(outside)):
            fixed = base | cube(outside, word)
            yield [(fixed.union(*(prefix_bits(("q", v), h-1, t)
                                  for v, t in zip(selected, holes))), w)
                   for holes, w in law.items()]


def check_capped_list(n, h):
    # Test the repair on one lifted activity minus a constant.
    terms, bad = selector(n, h)
    residual = [(cube(("a", "b"), u), F(1, 2**n)) for u in ((0, 1), (1, 0))]
    residual += [(EMPTY, F(-1, 2**n))]
    repair = list(multiply(residual, list(terms.items())))
    assert expand(repair) == expand(residual)
    p = exposure(n, h)
    # Compare the actual cap for each term with its source-based upper bound.
    hit = Counter()
    cap = Counter()
    draws = 0
    for law in restricted_laws(n, h):
        draws += 1
        evaluation = {}
        for u in terms:
            evaluation[u] = sum(w for x, w in law if u <= x)
        assert sum(c*evaluation[u] for u, c in terms.items()) == 1
        assert all(not sum(w for x, w in law if u <= x) for u in bad)
        for u, c in terms.items():
            if evaluation[u]:
                hit[u] += 1
                cap[u] += min(1, abs(c*evaluation[u]))
    assert sum(cap.values()) >= draws
    assert all(hit[u] <= p*draws and cap[u] <= hit[u] for u in terms)
    print("selector terms, draws, maximum hit rate, bound",
          len(terms), draws, F(max(hit.values()), draws), p)


def collision_controls(n, h):
    # Fix two selector pins to the first two labels. Only samples with both
    # pins can contribute. Test every hole refinement of their common descent.
    labels = range(1, n+1)
    law = marginal(h)
    fixed = step(("q", 1), h-1, 1, True) | step(("q", 2), h-1, 1, True)
    remaining = [(("q", v), j) for v in labels for j in range(1, h-1)
                 if (("q", v), j) not in dict(fixed)]
    draws = perm(n, h)*2**((h-2)*(n-h))
    rates = Counter()
    outside_ascent = False
    for tail in permutations(range(3, n+1), h-2):
        selected = (1, 2) + tail
        others = set(labels)-set(selected)
        outside = [(("q", v), j) for v in sorted(others) for j in range(1, h-1)]
        for word in product(range(2), repeat=len(outside)):
            bits = dict(zip(outside, word))
            if any(bits[("q", v), j] < bits[("q", v), j+1]
                   for v in others for j in range(1, h-2)):
                outside_ascent = True
            values = Counter()
            for holes, w in law.items():
                if holes[:2] != (1, 1):
                    continue
                x = dict(bits)
                for v, t in zip(selected, holes):
                    x.update(prefix_bits(("q", v), h-1, t))
                for mask in product((0, 1), repeat=len(remaining)):
                    u = tuple((key, x[key]) for key, keep in zip(remaining, mask) if keep)
                    values[u] += w
            for u, w in values.items():
                if w:
                    assert set(selected) <= {v for ((_, v), _), _ in fixed | set(u)}
                    rates[u] += 1
    assert h == 3 or outside_ascent
    assert rates and max(rates.values()) <= exposure(n, h)*draws
    print("collision h, active refinements, maximum hit rate, bound",
          h, len(rates), F(max(rates.values()), draws), exposure(n, h))


def cost_checks():
    for h in range(3, 41):
        n = 2**h
        p = exposure(n, h)
        assert p == F(comb(2*h-4, h-2), 2**(h-2)*h*(h-1)*comb(n, h))
        assert 1 <= p*(4*n*h)**h
        if h >= 15:
            q = n//32
            assert 4*h+2 < q
            assert 2**min(n, 10000) > 5*n*(4*n*h)**h
            # From (3/4)^3 < 1/2, avoid exponents exponential in h.
            assert q//3 > h*h and p >= F(1, n**h)
            assert n*n//2-h > h*h
    print("finite exponent comparisons passed")


if __name__ == "__main__":
    for h in range(3, 7):
        marginal(h)
    check_capped_list(4, 3)
    check_capped_list(5, 3)
    collision_controls(4, 3)
    collision_controls(6, 4)
    cost_checks()
