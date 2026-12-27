"""Deterministic stress tests for proof.md. Run with python3 -B check.py."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import ceil, comb, factorial, fsum, lcm, log, log2, prod

H = 4
ROWS = range(H)
FULL = frozenset(ROWS)


def hits(rows, word):
    return all(i in s for i, s in zip(word, rows, strict=True))


def test_injections():
    """Every nonempty-list system on a subset of four rows up to row order."""
    possible = [frozenset(i for i in ROWS if mask >> i & 1)
                for mask in range(1, 1 << H)]
    systems = square = estimates = 0
    for m in range(1, H + 1):
        power = lcm(*range(1, m + 1))
        beta = Fraction(m, H)
        prob_m = comb(H, m) * beta**m * (1 - beta)**(H - m)
        assert prob_m >= Fraction(1, H + 1)
        for rows in combinations_with_replacement(possible, m):
            systems += 1
            degrees = [sum(i in s for s in rows) for i in ROWS]
            counts = []
            for visited in combinations(ROWS, m):
                square += 1
                count = sum(hits(rows, x) for x in permutations(visited))
                if all(degrees[i] for i in visited):
                    assert count**power <= prod(factorial(degrees[i])**(power // degrees[i])
                                                for i in visited)
                else:
                    assert count == 0
                counts.append(count)
            direct = sum(hits(rows, x) for x in permutations(ROWS, m))
            assert direct == sum(counts)
            hit_rate = Fraction(direct, comb(H, m) * factorial(m))
            a = [(factorial(k)**(1 / k) / factorial(m)**(1 / m)) if k else 0.
                 for k in degrees]
            terms = [prod(a[i] for i in subset) for subset in combinations(ROWS, m)]
            upper = fsum(terms) / len(terms)
            assert hit_rate <= upper + 1e-12
            for q in range(max(H // 2, *map(len, rows)), H + 1):
                estimates += 1
                d = q / H
                adjusted = prod(1 + float(beta) * (ai - d) / d for ai in a)
                assert upper * prob_m <= d**m * adjusted + 1e-12
                if direct:
                    y = [float(beta) * (k / m - d) / d for k in degrees]
                    assert abs(fsum(y) + sum(d - len(s) / H for s in rows) / d) < 1e-12
                    e = max(ai - k / m for ai, k in zip(a, degrees))
                    # Use the actual positive error, often far below the analytic cap.
                    e = max(e, 0.)
                    assert e <= 2 * (1 + log(m)) / m
                    assert log(adjusted) <= (fsum(t - t*t / 4 for t in y)
                                              + 1.5 * m * e / d + 1e-12)
    print("projection systems", systems, "square restrictions", square,
          "budget estimates", estimates)


def test_decoder():
    """All properly three-colored four-row query patterns by choosing the colors."""
    halves = [frozenset((0, i)) for i in range(1, H)]
    tables = list(product((0, 1), repeat=H))
    parity = [x for x in tables if sum(x) % 2 == 0]
    assert len(parity) == 8
    # The first three report bits determine the fourth by even parity.
    assert all(m[3] == sum(m[:3]) % 2 for m in parity)
    checked = 0
    for colors in product(range(3), repeat=H):
        for u, v in product(ROWS, repeat=2):
            if u != v and colors[u] == colors[v]:
                continue
            # The edge and repeated-row tests can be projected onto these two lists.
            for left, right in product((0, 1), repeat=2):
                if u == v and left != right:
                    continue
                a = halves[colors[u]]
                b = halves[colors[v]]
                a = FULL - a if left else a
                b = FULL - b if right else b
                union = a | b
                assert len(union) == (2 if u == v else 3)
                for table in tables:
                    report = next(m for m in parity if all(m[i] == table[i] for i in union))
                    for i, j in product(a, b):
                        if u != v or i == j:
                            assert (report[i], report[j]) == (table[i], table[j])
                    checked += 1
    # Reusing a common split throughout each of two groups can fail at one bridge.
    assert len(halves[0] | (FULL - halves[0])) == 4
    print("legal list and table cases", checked)


def test_counting_obstruction():
    # Two cycles of length n. At most this many choices of the cycle cuts and
    # the mismatch pattern. Compare to the least number of possible images.
    for n in (100, 200, 400, 800, 1600):
        r = n // 100
        choices = 4 * sum(comb(2*n, j) for j in range(r + 1))
        mismatch = sum(comb(n, j) for j in range(r + 1))
        assert choices * mismatch < 2**(n // 5) <= comb(n, n // 5)
    print("balanced-cut union bound checked at five cycle lengths")


def test_cover_costs():
    # Pair every row in two cycles by the identity. Partition into consecutive
    # groups of k matched pairs, marking the first pair of each group.
    for k in (64, 256, 1024):
        h = 2 * k**2
        z, s = 2 * k, 2 * (k - 1)
        gamma = (z * log(h / z) + log(1 + h * log(h))) / (h - z)
        size = ceil(h * (0.5 + gamma)) + s
        overhead = ceil(log2(1 + h * log(3)))
        assert z <= size <= h and 0 < gamma < 0.5
        # The least coverage for these parameters is at distinct indices per group.
        log_prob = (z * log(z / h)
                    + k * fsum(log((size - j) / (h - j)) for j in range(s)))
        assert h * log(2) + log_prob >= log(1 + h * log(h))
        q = size + z + overhead
        assert 2 * z <= size + z and q <= h
        print("identity matching", h, "rows, upper bound", q, "bits")


if __name__ == "__main__":
    test_injections()
    test_decoder()
    test_counting_obstruction()
    test_cover_costs()
