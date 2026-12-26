"""Exact finite replay of (9)-(11) with a compact polynomial test density.

Use rational parameters and a normalized (1-u²)^3 on [-1,1] to test all
signed and scaling identities. The asymptotic Gaussian bounds are separate.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, lcm, prod


def beta(n, m):
    return F(comb(m-2, n-1), n*n * 2**(m-2))


def choices(n):
    return tuple(1 << c for c in range(n))


def moment(k):
    if k < 0 or k % 2:
        return F(0)
    return F(35, 16)*sum(F((-1)**j*comb(3, j), k+2*j+1) for j in range(4))


A, GAMMA = F(2, 3), F(1, 17)


def integrate_power(r, slope, k, small):
    """Move derivatives to powers by integration by parts."""
    def moved(t):
        first = -t * moment(t-1)
        if small:
            return first
        return (moment(t)*(1+F(t+1, 2)) + A*first
                + F(t*(t-1), 2)*moment(t-2))
    return sum(comb(k, t)*r**(k-t)*(-slope)**t*moved(t) for t in range(k+1))


def atom_table(n, m, r, slope, small=False):
    """Expand the integral by occupancies, then integrate over u."""
    d = m-n
    coefficients = [
        F(d*comb(m, n)*(-1)**(n-j)*factorial(m-j-1), factorial(m)*n**(m-j))
        * integrate_power(r, slope, m-j, small) for j in range(n+1)]

    @cache
    def atom(counts):
        e = [1] + [0]*n
        for v in counts:
            for i in range(n, 0, -1):
                e[i] += v*e[i-1]
        return sum(a*b for a, b in zip(coefficients, e))

    holes = choices(n)
    return {word: atom(tuple(sorted(word.count(c) for c in holes)))
            for word in product(holes, repeat=m)}


def quadrature(degree):
    """Exact Lagrange rule for each integrand including the density."""
    nodes = [F(2*i-degree, degree+2) for i in range(degree+1)]
    for x in nodes:
        poly = [F(1)]
        for y in nodes:
            if x != y:
                poly = [(a-y*b)/(x-y) for a, b in zip([0]+poly, poly+[0])]
        weight = sum(c*F(2, i+1) for i, c in enumerate(poly) if not i % 2)
        g = F(35, 32)*(1-x*x)**3
        gp = -F(35*6, 32)*x*(1-x*x)**2
        gpp = -F(35*6, 32)*(1-x*x)*(1-5*x*x)
        yield x, weight*g, weight*gp, weight*(g+A*gp+(gpp-x*gp)/2)


def evaluator(n, m, r, slope, small=False):
    """Evaluate the separate bracket formulas by a permanent recurrence."""
    d, N = m-n, m-2
    holes = tuple(range(n))
    v = n
    nodes = []
    for x, g, gp, tilt in quadrature(m+6):
        R = r-slope*x
        # Reduce the products to integers before taking normalized permanents.
        den = n*R.denominator
        rows = []
        for mask in range(1 << n):
            V = 2*R.numerator*mask.bit_count()
            rows.append(tuple(2*den*((mask >> j) & 1)-V for j in holes)+(V,))
        nodes.append((R, g, gp if small else tilt, den, rows))

    @cache
    def per(z, masks, slots):
        if not slots:
            return 1
        row = nodes[z][4][masks[0]]
        return sum(row[c]*per(z, masks[1:], slots[:i]+slots[i+1:])
                   for i, c in enumerate(slots) if row[c])

    @cache
    def collision(masks):
        assert len(masks) == N and d >= 2
        result = 0
        for z, (R, _, weight, den, _) in enumerate(nodes):
            B = [per(z, masks, holes[:c]+holes[c+1:]+(v,)*(d-1)) for c in holes]
            D = per(z, masks, holes+(v,)*(d-2))
            Z = 2*R*B[0] + R*R*((d-1)*D-sum(B))/n
            result += weight*Z/(den**N*factorial(N))
        return result

    def ordinary(masks):
        assert len(masks) == m
        value = 0
        for z, (R, g, _, den, _) in enumerate(nodes):
            U = F(per(z, masks, holes+(v,)*d), den**m*factorial(m))
            value += g*n*m*(m-1)*slope/R*U/4
        return value  # integral of g' times P, in beta units

    def total():
        return sum(w*sum(comb(m, c)*(1-R)**c*R**(m-c) for c in range(n+1))
                   for R, _, w, _, _ in nodes)

    return collision, ordinary, total


def restrict(mask, holes):
    return sum(1 << c for c, bit in enumerate(holes) if bit & mask)


def check(n, m):
    r, slope = F(n, m), F(1, 9)
    scale = F(n-2, n-1)
    p, l = n-2, m-1
    big = atom_table(n, m, r, slope)
    little = atom_table(p, l, scale*r, scale*slope, True)
    large_Z, _, tail = evaluator(n, m, r, slope)
    small_Z, ordinary, _ = evaluator(p, l, scale*r, scale*slope, True)
    T = beta(n, m)
    holes, pairs = choices(n), list(combinations(choices(n), 2))
    outside = {(s, t): tuple(c for c in holes if c != s and c != t)
               for s, t in pairs}
    # Build the one signed measure on actual row subsets before choosing a test.
    weights = defaultdict(F, big)
    for (s, t), rest in outside.items():
        new = dict(zip(choices(p), rest))
        for word, coefficient in little.items():
            others = tuple(new[b] for b in word)
            weight = T*GAMMA*coefficient/beta(p, l)
            for i in range(m):
                for row, w in ((s, weight/2), (t, weight/2), (s+t, -weight)):
                    weights[others[:i]+(row,)+others[i:]] += w
    assert sum(weights.values()) == sum(big.values()) == tail()
    assert len(weights) == n**m+m*comb(n, 2)*p**l
    den = lcm(*(v.denominator for v in weights.values()))
    raw = {board: int(den*v) for board, v in weights.items()}
    for board in raw:
        assert all(board)
        doubles = [x for x in board if x.bit_count() > 1]
        if doubles:
            assert len(doubles) == 1 and doubles[0].bit_count() == 2
            assert sum(bool(x & doubles[0]) for x in board) == 1

    # By symmetry pin the first row to holes 0,1. Only singletons in the
    # complement survive on other rows, with arbitrary additional restrictions.
    nrow = 0
    for masks in combinations_with_replacement(range(1 << p), l):
        options = [tuple(c for i, c in enumerate(holes[2:]) if mask >> i & 1)
                   for mask in masks]
        actual = sum(raw[(3,)+others] for others in product(*options))
        assert F(actual, den) == -T*GAMMA*ordinary(masks)
        nrow += 1

    # A collision pins two singletons to hole 0. Every literal conjunction
    # restricts each remaining row independently. Collapse only equal traces.
    pairs = [pair for pair in pairs if 1 not in pair]
    states = holes + tuple(s+t for s, t in pairs)
    traces = set()
    for kinds in product((-1, 0, 1), repeat=n):
        pos = sum(b for b, k in zip(holes, kinds) if k == 1)
        neg = sum(b for b, k in zip(holes, kinds) if k == -1)
        traces.add(tuple(b for b in states if pos & b == pos and not neg & b))
    traces = sorted(traces)
    mask = {tr: sum(b for b in tr if b in holes) for tr in traces}
    tests = {tr: [((s, t), int(s in tr)+int(t in tr)-2*int(s+t in tr))
                  for s, t in pairs] for tr in traces}
    reduced = {(tr, st): restrict(mask[tr], outside[st]) for tr in traces for st in pairs}
    ncol = active = 0
    for box in combinations_with_replacement(traces, m-2):
        ncol += 1
        if not box[0]:  # impossible trace on the entire support
            continue
        actual = sum(raw.get((1, 1)+w, 0) for w in product(*box))
        expected = large_Z(tuple(sorted(mask[tr] for tr in box)))
        diff = 0
        for i, tr in enumerate(box):
            for st, factor in tests[tr]:
                if factor:
                    masks = tuple(sorted(reduced[o, st] for o in box[:i]+box[i+1:]))
                    diff += factor*small_Z(masks)
        active += bool(diff)
        assert F(actual, den)/T == expected+GAMMA*diff/2
    assert active and ncol == comb(len(traces)+m-3, m-2)
    print(f"n={n} m={m} atoms={len(raw)} row={nrow} traces={len(traces)} "
          f"collision={ncol} nonzero perturbation={active}")


if __name__ == "__main__":
    assert moment(0) == 1
    for size in ((3, 5), (3, 6), (3, 7), (4, 6)):
        check(*size)
