"""Exact adverse tests for the three statements. Run with python3 -B stress.py."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random


def add(*weighted):
    out = Counter()
    for k, row in weighted:
        for key, v in row.items():
            out[key] += k * v
    return {key: v for key, v in out.items() if v}


def unit(i):
    return {i: 1}


def rank(rows, omit=()):
    """Rational row rank after deleting columns."""
    pivots = {}
    for row in rows:
        r = {j: Fraction(v) for j, v in row.items() if j not in omit and v}
        while r:
            p = min(r)
            if p not in pivots:
                pivots[p] = {j: v / r[p] for j, v in r.items()}
                break
            r = add((1, r), (-r[p], pivots[p]))
    return len(pivots)


def exercise(B, m, h, p, exhaustive=False):
    modes = [(s, a) for s in range(2, B + 1) for a in range((s - 1) * m)]
    cells = [(a, e, i, j) for a in modes for e in range(h)
             for i in range(1, p + 1) for j in range(1, p + 1)]
    private = [(name, a, e, i) for name in ("X", "Y") for a in modes
               for e in range(h) for i in range(1, p + 1)]
    tables = [("C", s, e, i, j) for s in range(2, B + 1) for e in range(h)
              for i in range(1, p + 1) for j in range(1, p + 1)]
    raw = [("b", a) for a in modes] + private + tables
    coord = {k: i for i, k in enumerate(raw)}
    cols = {coord[k] for k in tables}
    n = len(raw)
    gaps = []

    def var(*k):
        return unit(coord[k])

    def hinge(form):
        gaps.append(form)
        return unit(n + len(gaps) - 1)

    def maximum(forms):
        it = iter(forms)
        val = next(it)
        for other in it:
            val = add((1, val), (1, hinge(add((1, other), (-1, val)))))
        return val

    def score(a, e, i, j):
        return add((1, var("X", a, e, i) if i else {}),
                   (1, var("Y", a, e, j) if j else {}),
                   (1, var("C", a[0], e, i, j) if i and j else {}))

    outer = [{}]
    for a in modes:
        value = var("b", a)
        for e in range(h):
            best = maximum(score(a, e, i, j) for i, j in product(range(p+1), repeat=2))
            value = add((1, value), (1, best))
        outer.append(value)
    ans = maximum(outer)
    # Two distinct shared gates switch at every probe and cancel in sum.
    xmax = maximum(var(*k) for k in private if k[0] == "X")
    q = add((1, xmax), (1, var(*tables[0])))
    pair = (len(gaps), len(gaps) + 1)
    left, right = hinge(q), hinge(q)
    r = add((1, left), (-1, q))
    tied_price = hinge(r)
    tied_base = hinge(left)
    tied_both = hinge(add((1, left), (-1, right)))
    # r and left are nonnegative. Every correction vanishes globally.
    out = add((1, ans), (3, left), (-3, right), (2, tied_price), (-2, r),
              (5, tied_base), (-5, left), (7, tied_both))
    G = len(gaps)

    def forward(center, baseline=None):
        # Propagate the raw linear forms. Break a central tie by the first
        # nonzero coefficient, as for perturbations (1/R,...,1/R^n).
        forms = [unit(j) for j in range(n)]
        bits, derivatives, persistent = [], [], []
        point = [z * 100**n + 100**(n-1-i) for i, z in enumerate(center)]
        for g, gap in enumerate(gaps):
            slope = add(*[(v, forms[j]) for j, v in gap.items()])
            main = sum(c * center[j] for j, c in slope.items())
            sign = main or (slope[min(slope)] if slope else 0)
            # Check at the concrete common rational perturbation too.
            actual = sum(c * point[j] for j, c in slope.items())
            assert (sign > 0, sign < 0) == (actual > 0, actual < 0)
            if not slope:
                persistent.append(g)
            bit = int(sign > 0) if slope or baseline is None else baseline[g]
            bits.append(bit)
            forms.append(slope if bit else {})
            derivatives.append({j: c for j, c in slope.items() if j in cols})
        result = add(*[(v, forms[j]) for j, v in out.items()])
        return bits, derivatives, {j: c for j, c in result.items() if j in cols}, persistent

    def reverse(bits):
        weights = Counter(out)
        for g in reversed(range(G)):
            if bits[g]:
                for j, c in gaps[g].items():
                    weights[j] += weights[n + g] * c
        return [weights[n + g] for g in range(G)]

    center = [-1] * len(modes) + [-3] * len(private) + [0] * len(tables)
    t, S, zero, ties = forward(center)
    assert not zero and ties[-2:] == [G-2, G-1] and G-3 not in ties
    payers = [set() for _ in gaps]
    contributions = []
    wrong = 0
    old = reverse(t)
    for a, e, i, j in cells:
        new = center.copy()
        new[coord["X", a, e, i]] += 5
        new[coord["Y", a, e, j]] += 5
        u, _, target, locked = forward(new, t)
        assert locked[-2:] == [G-3, G-1] and G-2 not in locked
        assert all(u[g] == t[g] for g in locked)
        assert target == var("C", a[0], e, i, j)
        adj = reverse(u)
        z = {g: adj[g] * (u[g] - t[g]) for g in range(G)
             if S[g] and u[g] != t[g] and adj[g]}
        assert add(*[(v, S[g]) for g, v in z.items()]) == target
        assert (z[pair[0]], z[pair[1]]) == (3, -3)
        wrong += add(*[(old[g] * (u[g] - t[g]), S[g]) for g in range(G)]) != target
        contributions.append(z)
        for g in z:
            payers[g].add(a)
    assert wrong == len(cells)

    degrees = list(map(len, payers))
    all_gates = set(range(G))

    def partial(H):
        return [add(*[(v, S[g]) for g, v in z.items() if g in H]) for z in contributions]

    assert rank(partial(set(pair))) == 0
    assert all(rank(partial({g})) == 1 and degrees[g] == len(modes) for g in pair)
    if exhaustive:
        sets = [set(tup) for k in range(G+1) for tup in combinations(all_gates, k)]
    else:
        rng = Random(71)
        sets = [{g for g in all_gates if degrees[g] > b} for b in range(len(modes)+1)]
        sets += [{g for g in all_gates if rng.getrandbits(1)} for _ in range(50)]
        sets += [set(pair), {pair[0]}, {pair[1]}, all_gates]
    for H in sets:
        W = partial(H)
        u = rank(W)
        missing, budget = 0, sum(degrees[g] for g in all_gates - H)
        weighted = 0
        T = h*p*p
        for s in range(2, B+1):
            ins = {coord[k] for k in tables if k[1] == s}
            x = T - (u - rank(W, ins))
            assert 0 <= x <= T
            missing += x
            weighted += (s-1)*m*x
        assert weighted <= budget
        assert m*missing*(missing+T) <= 2*T*budget
    print((B, m, h, p), "gates", G, "probes", len(cells), "wrong adjoint misses",
          wrong, "subsets tested", len(sets))


def losses():
    checked = tight = 0
    for q, T in product(range(1, 7), range(1, 6)):
        for x in product(range(T+1), repeat=q):
            D = sum(x)
            gap = 2*T*sum(j*v for j, v in enumerate(x, 1)) - D*(D+T)
            assert gap >= 0
            assert (gap == 0) == (x == (T,)*(D//T) + (0,)*(q-D//T))
            checked += 1
            tight += int(gap == 0)
    print("deficits", checked, "tight", tight)


def grid():
    modes = [(s, a) for s in (2, 3) for a in range(2*(s-1))]
    choices = (1, 2)
    valid = [((a, i), (a, j), (a[0], i, j)) for a in modes
             for i, j in product(choices, repeat=2)]

    def value(x, y, c):
        # A marker never matches index zero. Include the zero-length axes.
        return max((x == (a, i)) + (y == (a, j)) + (c == (a[0], i, j))
                   for a in modes for i, j in product(range(3), repeat=2))

    grid_values = {}
    for w in product(*(set(group) for group in zip(*valid))):
        grid_values[w] = value(*w)
        assert (grid_values[w] == 3) == (w in valid)
    edges = Counter()
    for u, v in combinations(valid, 2):
        k = int(u[0] == v[0])
        mixed = [a[:k] + (b[k],) + a[k+1:] for a, b in ((u, v), (v, u))]
        assert all(grid_values[z] <= 2 for z in mixed)
        edges[k] += 1
    print("grid", len(grid_values), "compatible", len(valid), "swap X/Y", edges[0], edges[1])


if __name__ == "__main__":
    exercise(2, 1, 1, 1, exhaustive=True)
    exercise(3, 2, 2, 2)
    losses()
    grid()
