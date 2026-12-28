"""Finite checks for the color product and canonical message classes."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, log


def color_projections():
    # All nonempty sides on a two-point alphabet with four colors.
    # A projected rectangle can itself serve as the whole base relation.
    sides = []
    for mask in range(1, 256):
        left = {divmod(i, 4) for i in range(8) if mask & (1 << i)}
        sides.append((left, {x for x, _ in left}, {a for _, a in left}))
    feasible = balanced = nonproducts = 0
    for (u, rows, a), (v, cols, b) in product(sides, repeat=2):
        if a & b:
            continue
        feasible += 1
        fibers = {(i, j) for _, i in u for _, j in v}
        assert len(fibers) == len(a)*len(b) <= 4
        assert len(rows)*len(cols)*len(fibers) >= len(u)*len(v)
        if len(fibers) == 4:
            assert len(a) == len(b) == 2
            balanced += 1
            nonproducts += len(u)*len(v) < 4*len(rows)*len(cols)
    assert nonproducts
    return feasible, balanced, nonproducts


def product_cover():
    # A genuinely fractional base, four-point disequality.
    # Check exact coverage on the tensor product and each tight projection.
    n = 6
    base = range(4)
    colors = range(n)
    cuts = [set(b) for b in combinations(colors, n//2)]
    weights = {}
    for orig in combinations(base, 2):
        for c, cut in enumerate(cuts):
            weights[orig, c] = F(1, 2*comb(n-2, n//2-1))
    assert sum(weights.values()) == 3*F(4*(n-1), n)
    tests = 0
    for x, z in product(base, repeat=2):
        projected = [(cut, weight) for (orig, cut), weight in weights.items()
                     if x in orig and z not in orig]
        if x != z:
            assert sum(weight for _, weight in projected) == F(4*(n-1), n)
            for cut in range(len(cuts)):
                assert sum(w for c, w in projected if c == cut) <= F(4, n)
        for a, b in product(colors, repeat=2):
            cover = sum(w for c, w in projected if a in cuts[c] and b not in cuts[c])
            assert cover == int(x != z and a != b)
            tests += 1
    return tests


def canonical():
    # Two rows of three symbols, arbitrary indicator for the first message.
    # At a fixed cell and row, answer on the projection as required, and
    # choose an arbitrary set of symbols on which to allow wrong answers.
    symbols = range(3)
    words = list(product(symbols, repeat=2))
    tables = list(product(range(2), repeat=3))
    priors = [(i, j, 5-i-j) for i in range(6) for j in range(6-i)]
    checks = strict = masses = 0
    for bits in range(1 << len(words)):
        cells = [{w for k, w in enumerate(words) if ((bits >> k) & 1) == t}
                 for t in (0, 1)]
        projections = []
        for cell in cells:
            for j in range(2):
                proj = {w[j] for w in cell}
                projections.append(proj)
                for forbidden in range(8):
                    if any((forbidden >> x) & 1 for x in proj):
                        continue
                    def report(y, z):
                        return y[z] ^ ((forbidden >> z) & 1)
                    enlarged = {x for x in symbols if all(
                        report(y, z) == y[z] for y in tables for z in symbols if x == z)}
                    assert proj <= enlarged
                    assert enlarged == {x for x in symbols if not ((forbidden >> x) & 1)}
                    strict += proj < enlarged
                    checks += 1
        for p in priors:
            raw = [sum(p[x]*p[z] for x, z in cell) for cell in cells]
            assert sum(raw) == 25
            best = max(sum(p[x] for x in proj) for proj in projections)
            assert 2*best**2 >= 2*max(raw) >= 25
            masses += 1
    return checks, strict, masses


def budgets():
    # Exact fourth-power comparison for the coefficient before VC rounding.
    # Here w is rational, and the size of the color set can be huge.
    r = 2**16
    cases = 0
    for a in range(1, 101):
        for den in range(1, a+1):
            w = F(a, den)
            for n in [4, 6, 16, 2**256]:
                W = r*w*F(4*(n-1), n)
                assert 3*r*w <= W < 4*r*w
                assert (F(2, r)**4)*W**3 < w**3/16
                cases += 1
    return cases


def lifted_charges():
    # Conservative estimates in the tiny-weight version of the sharp example.
    # Cover every possible number of admitted clones with mass at most 1/2
    # in a finite private class. Bound the number of live endpoint terms
    # by the number of original suppliers times their full endpoint weight.
    cases = 0
    for g, l, n in product([3, 8, 16], [16, 32], [4, 16, 64]):
        slots = g*l*((64*g**3+l-1)//l)
        w0 = slots + g*l + 2
        w1 = 64*g**4
        c = 4*(n-1)/n
        W = c*(w0+w1)
        p = int(W**0.75)
        k = 32*W/p
        D = log(W)
        scales = [1/(64*(1+log(D)))]
        while scales[-1] < D**4:
            scales.append(2*scales[-1])
        r = k/(4*g)
        b = k*w0/(2*g*l*(w0+w1))
        for touched in range(1, 2*g+1):
            for full in range(touched+1):
                a = (touched*(n-1)+full)/(2*g*n)
                if a > 0.5:
                    continue
                gain = sum(s*r/(s+r)-a*s*r/(a*s+r) for s in scales)/len(scales)
                charge = 4*c*touched*(1-a+gain/b)
                assert charge <= k*(-a*log(a)-(1-a)*log(1-a))
                cases += 1
    return cases


if __name__ == "__main__":
    print("rectangles, balanced, balanced nonproducts", color_projections())
    print("tensor incidences and nonincidences", product_cover())
    print("canonical classes, strict enlargements, product laws", canonical())
    print("budget coefficients", budgets())
    print("private class charge bounds", lifted_charges())
