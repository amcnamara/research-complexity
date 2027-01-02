"""Checks for simultaneous signed count formulas. Exact integer arithmetic."""
from itertools import combinations, product
from math import comb, prod


def rays(n, d, parity):
    nodes = [j for j in range(-1, n+2) if j % 2 == parity]
    for roots in combinations(nodes, d):
        rest = [j for j in nodes if j not in roots]
        if any(sum(a < r < b for r in roots) % 2 for a, b in zip(rest, rest[1:])):
            continue
        # Pair all interior runs; keep one outer root of each odd
        # boundary run as a nonnegative linear factor on 0,...,n.
        remaining = list(roots)
        left = sum(r < rest[0] for r in roots) % 2
        right = sum(r > rest[-1] for r in roots) % 2
        if left:
            assert remaining.pop(0) == nodes[0]
        if right:
            assert remaining.pop() == nodes[-1]
        assert len(remaining) % 2 == 0
        centers = []
        for a, b in zip(remaining[::2], remaining[1::2]):
            assert b == a+2
            centers.append(a+1)
        vals = []
        for j in range(-1, n+2):
            factor = (j-nodes[0])**left*(nodes[-1]-j)**right
            val = (-1)**right*prod(j-r for r in roots)
            assert val == factor*prod((j-1-v)*(j+1-v) for v in centers)
            if j % 2 == parity:
                assert val >= 0
            if 0 <= j <= n:
                assert factor >= 0
                vals.append(val)
        yield vals


def test_pairs():
    tests = negative_terms = 0
    for d in range(1, 5):
        for n in (10*d+2, 10*d+3):
            choose = [comb(n, j) for j in range(n+1)]
            first, second = [list(rays(n, d, parity)) for parity in (0, 1)]
            for p in first:
                w = [a*b for a, b in zip(choose, p)]
                for q in second:
                    terms = [a*b for a, b in zip(w, q)]
                    assert sum(terms) > 0
                    negative_terms += min(terms) < 0
                    tests += 1
    return tests, negative_terms


def test_symmetric():
    count = 0
    for d in range(1, 5):
        n = 10*d-2
        for coeff in product((-1, 0, 1), repeat=d+1):
            values = [sum(c*t**i for i, c in enumerate(coeff)) for t in range(n+3)]
            norm = sum(comb(n+2, j)*v*v for j, v in enumerate(values))
            # All quantities share denominator 2^(n+2).
            influence = sum(comb(n, j)*((values[j]-values[j+1])**2+
                                        (values[j+1]-values[j+2])**2)
                            for j in range(n+1))//2
            # Clear the factor of two in the influence separately.
            twice = sum(comb(n+1, j)*(values[j]-values[j+1])**2 for j in range(n+2))
            assert twice % 2 == 0 and 2*influence == twice
            corr = 4*sum(comb(n, j)*values[j]*values[j+2] for j in range(n+1))
            assert (n+2)*influence <= d*norm
            assert 2*corr >= norm-10*influence >= 0
            count += 1
    return count


def test_character():
    count = 0
    for m in range(3, 10):
        freq = [a for a in range(1 << m) if a.bit_count() <= 1]
        allowed = {a ^ b for a, b in product(freq, repeat=2)}
        values = [sum((j+1)*(-1)**((a & z).bit_count())
                      for j, a in enumerate(freq)) for z in range(1 << m)]
        for mask in range(1 << m):
            if mask not in allowed:
                assert sum(v*v*(-1)**((mask & z).bit_count())
                           for z, v in enumerate(values)) == 0
                count += 1
    return count


if __name__ == "__main__":
    print("Ray pairs and pairs with negative terms", test_pairs())
    print("Symmetric polynomials", test_symmetric())
    print("Character balances", test_character())
