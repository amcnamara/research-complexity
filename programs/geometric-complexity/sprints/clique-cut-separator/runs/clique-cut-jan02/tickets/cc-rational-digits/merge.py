"""Small exact tests of the reserve calculation. Standard library only."""
from itertools import combinations, product
from fractions import Fraction as Q
from math import comb


def inverse(A):
    """Rational inverse, also used for the common-component projector test."""
    n = len(A)
    rows = [[Q(x) for x in row]+[Q(i == j) for j in range(n)]
            for i, row in enumerate(A)]
    for i in range(n):
        j = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(n):
            if j != i and rows[j][i]:
                a = rows[j][i]
                rows[j] = [u-a*v for u, v in zip(rows[j], rows[i])]
    return [row[n:] for row in rows]


def design():
    # The parity difference on transversals of five pairs has zero
    # moments through four. The odd transversals no longer appear.
    F = set(range(10))
    all_masks = [set(a) for a in combinations(sorted(F), 5)]
    mass = [1 + (-1)**sum(C) if len({i//2 for i in C}) == 5 else 1
            for C in all_masks]
    for k in range(5):
        for a in combinations(sorted(F), k):
            assert sum(w for C, w in zip(all_masks, mass) if set(a) <= C) == comb(10-k, 5-k)
    # The multiplier of a target A depends quadratically on the
    # overlap. Interpolate by the three possible pair types.
    A = all_masks[0]
    types = [{1, 2}, {0, 9}, {8, 9}]
    G = [[sum(comb(len(C & A), k) for C in all_masks if t <= C)
          for k in range(3)] for t in types]
    coeff = [row[0]*len(all_masks) for row in inverse(G)]
    miss = 0
    for A, m in zip(all_masks, mass):
        if m:
            continue
        miss += 1
        v = [sum(a*comb(len(C & A), k) for k, a in enumerate(coeff)) for C in all_masks]
        assert max(map(abs, v)) == v[all_masks.index(A)] == comb(10, 2)
        # Exact correction on all physical pairs including the exterior.
        for t in combinations(range(12), 2):
            u = F.intersection(t)
            assert sum(w*z for C, w, z in zip(all_masks, mass, v)
                       if u <= C) == len(all_masks)*(u <= A)
    return miss


def cuts(exterior, layout):
    markers, blocks = layout
    return {frozenset(markers.union(*choices)) for choices in product(*blocks)}


def rank(n, masks, extra=()):
    # Modular nonzero minors give exact lower bounds on real rank.
    d = list(combinations(range(n), 2))
    piv = {}
    p = 1009
    rows = [[int(i in A and j in A) for i, j in d] for A in masks]
    for row in rows+list(extra):
        for k in range(len(row)):
            x = row[k]
            if x == 0:
                continue
            if k not in piv:
                s = pow(x, -1, p)
                piv[k] = [(v*s) % p for v in row]
                break
            row = [(v-x*w) % p for v, w in zip(row, piv[k])]
    return len(piv)


def layouts():
    r = 5
    n = 3*r
    F = set(range(8, n))
    exterior = set(range(n)) - F
    base = ({0, 1}, [({2}, {3}), ({4}, {5}), ({6}, {7})])
    other = [
        (base, 3),
        (({0, 1}, [({2}, {5}), ({3}, {4}), ({6}, {7})]), 2),
        (({0, 1}, [({2, 4, 6}, {3, 5, 7})]), 1),
        (({0, 1, 2}, [({4}, {5}), ({6}, {7})]), 2),  # pin 2, filler 3
        (({0, 1, 2, 3}, [({4}, {5}), ({6}, {7})]), None),  # pin conflict
        (({0, 1}, [({2, 3, 6}, {4, 5, 7})]), None),  # odd cycle
    ]
    for L, h in other:
        assignments = [cuts(exterior, layout) for layout in (base, L)]
        common = set.intersection(*assignments)
        assert len(common) == (0 if h is None else 2**h)
        reserve = [A for mask in combinations(range(n), r)
                   if len((A := set(mask)) - F) <= 4
                   and any(all(len(S & A) in (1, 2) for S in layer)
                           for layer in assignments)]
        if h is not None:
            assert rank(n, reserve) == comb(n, 2)-1-h-comb(h, 2)
        else:
            k = rank(n, reserve)
            assert rank(n, reserve + [set(range(8, 8+r))]) == k
            # Check both signs of the singleton and pair replacements
            # via dummies for the absent bit (the empty pattern).
            def pref(*letters):
                U = set(letters)-{None}
                return U | set(range(8, 8+r-len(U)))
            opp = {x: x ^ 1 for x in range(2, 8)}
            for i in (0, 1):
                assert rank(n, reserve+[pref(i)]) == k
            def difference(*As):
                # Check total columns modulo the same prime.
                return [int(sum(i in A and j in A for A in As))
                        for i, j in combinations(range(n), 2)]
            # A conflict can leave a nontrivial annihilator. Explicit
            # negative replacements on the unpinned pairs must cost zero.
            extra = [difference(pref(i), pref(j)) for i, j in opp.items()]
            extra += [difference(pref(i, j), pref(opp[i], j), pref(opp[j]))
                      for i in opp for j in opp]
            assert rank(n, reserve, extra) == k
        yield h, len(reserve), rank(n, reserve)


if __name__ == "__main__":
    print("missing completions recovered", design())
    print("free components, reserve size, modular rank", list(layouts()))
