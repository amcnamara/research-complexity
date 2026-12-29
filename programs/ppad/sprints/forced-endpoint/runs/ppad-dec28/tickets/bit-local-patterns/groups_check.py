"""Exact checks for groups.md and counts.md. No external dependencies."""

from fractions import Fraction as Q
from itertools import product
from math import prod, comb


def check_operators():
    cases = 0
    for b in range(2, 7):
        z = Q(1, 2*b-1)
        rho = [Q(1, 2)] + [Q(1, 2*b)]*b

        def mean(x):
            return sum(a*u for a, u in zip(rho, x))

        def attenuate(x):
            e = mean(x)
            return [z*t + (1-z)*e for t in x]

        def action(x, atom):
            y = attenuate(x)
            if atom:
                y = [-v if i == atom else 0 for i, v in enumerate(y)]
            else:
                y = [y[0]] + [-v for v in y[1:]]
            return attenuate(y)

        def norm2(x):
            return mean([v*v for v in x])

        # Check quadratic forms on basis vectors and pair sums, then
        # some signed test vectors.
        basis = [[int(i == j) for j in range(b+1)] for i in range(b+1)]
        tests = [[x+y for x, y in zip(r, s)] for r, s in product(basis, repeat=2)]
        tests += list(product((-1, 1), repeat=b+1))
        for x in tests:
            for atom in range(b+1):
                ax = action(x, atom)
                assert norm2(ax) <= z*z*norm2(x)
                if atom:
                    assert action(ax, atom) == [-z*v for v in ax]
                else:
                    contrast = mean([x[0]] + [-v for v in x[1:]])
                    rest = norm2(x) - mean(x)**2 - contrast**2
                    assert z*z*norm2(x)-norm2(ax) == (z*z-z**4)*rest
                cases += 1
    return cases


def check_grouped():
    count = 0
    for m, b in [(3, 2), (4, 2), (3, 3)]:
        inputs = list(product(range(b+1), repeat=m))
        for d in range((m-1)//2+1):
            def polynomial(x):
                return sum((i+1)*prod(a for a in x[:i]) for i in range(d+1))
            w = {x: polynomial(x)**2 * b**x.count(0) for x in inputs}
            for req in inputs:
                signed = sum(v*(-1)**(m-x.count(0)) for x, v in w.items()
                             if all(a == 0 or a == z for a, z in zip(req, x)))
                assert abs(signed)*(2*b-1)**(m-2*d) <= sum(w.values())
                count += 1
    return count


def check_counts():
    count = 0
    for m in range(1, 15):
        for b in range(2, 11):
            for j in range(m+1):
                for d in range(m+1):
                    assert Q(comb(j, d), b**d * comb(m, d)) <= Q(1, b)**d
                    assert Q(comb(j, d), comb(m*b, d)) <= Q(1, b)**d
                    count += 1
    return count


def parity_test():
    # Full exact table with three different rejecting cells.
    n = 6
    patterns = [(3, -1), (-1, 3), (-2, -2)]
    scores = {}
    for x in range(2**n):
        scores[x] = (1, 1) if x.bit_count() % 2 == 0 else patterns[x % 3]
    seen = set()
    for x, (f, g) in scores.items():
        signs = f > 0, g > 0
        assert all(signs) == (x.bit_count() % 2 == 0)
        seen.add(signs)
        for a, d in product(range(6), repeat=2):
            test = (-1)**x.bit_count()*f**a*g**d
            special = (d % 2 == 0, a % 2 == 0)
            assert (test > 0) == ((signs == special) == all(special))
    assert len(seen) == 4
    return 36*len(scores)


if __name__ == "__main__":
    print("operators", check_operators())
    print("grouped tests", check_grouped())
    print("size pairs", check_counts())
    print("parity cells", parity_test())
