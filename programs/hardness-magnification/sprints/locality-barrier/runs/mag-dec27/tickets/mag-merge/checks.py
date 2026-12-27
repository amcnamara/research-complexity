"""Finite checks for common.md, decision.md and the separator comparison.

All toy acceptance sets are given explicitly. No circuit minimization is used.
Run with python3 -B checks.py and assertions enabled.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            col = row.bit_length() - 1
            if col not in pivots:
                pivots[col] = row
                break
            row ^= pivots[col]
    return len(pivots)


def polynomial_checks():
    # All evaluation functionals at distinct positions on the 4-cube.
    total = 0
    for degree in range(3):
        monomials = [m for m in range(16) if m.bit_count() <= degree]
        rows = [sum(1 << i for i, m in enumerate(monomials) if x & m == m)
                for x in range(16)]
        max_load = (1 << (degree + 1)) - 1
        for size in range(1, max_load + 1):
            for part in combinations(rows, size):
                assert binary_rank(part) == size
                total += 1
        # The next size need not work. A flat has one linear dependency.
        assert binary_rank(rows[:max_load + 1]) == max_load
    print("independent evaluation sets", total, "sharpness tests", 3)


def bucket_checks():
    # Exactly enumerate the uniform per-point bucket and vector choices.
    # For either bucket, at loads at most g the kernel bound applies.
    g, buckets, count = 2, 2, 4
    cases = full = 0
    for addresses in product(range(buckets), repeat=count):
        loads = Counter(addresses)
        constrained = max(loads.values()) <= g
        good = 0
        for vectors in product(range(1 << g), repeat=count):
            ranks = [binary_rank(v for i, v in enumerate(vectors) if addresses[i] == j)
                     for j in range(buckets)]
            matrix = [v << (g * a) for a, v in zip(addresses, vectors)]
            assert binary_rank(matrix) == sum(ranks)
            cases += 1
            good += int(sum(ranks) == count)
        # When both loads are two, each invertible 2 by 2 matrix has 6 choices.
        assert good == (36 if constrained else 0)
        full += good
    for m in range(1, 11):
        for h in range(1, m + 1):
            bad = sum(comb(m, i) for i in range(h, m + 1))
            for k in range(1, h + 1):
                assert bad * comb(h, k) <= comb(m, k) * (1 << (m - k))
    print("bucket matrices", cases, "full rank", full)


def finite_parameters():
    # Take ell = 2^j for integer arity and no floating-point logs.
    for j in (13, 14, 15):
        ell = 1 << j
        n, s = 1 << (ell // 2), 1 << ell
        u, a, b = ell - 6*j, ell - 5*j, 10*ell**2
        M, R = 1 << a, ell**3
        g = s * (u - 2) // M
        D = M * g
        t = (ell - 4) * D // ell
        d = (t - 1).bit_length()
        r = g.bit_length() - 1
        monomials = sum(comb(b, i) for i in range(r + 1))
        assert M % R == 0
        groups = (R + u - 1) // u
        gates = (2 + 4*n*b + (r + 4*(a + g))*monomials + 5*g
                 + (M//R + R + 1)*a + groups*(1 << u) + (D//R)*(groups + 1))
        assert gates < s
        # Each of the two compression losses is below 1/4. For the
        # last union, bound exp(-x) by 2^(-floor(x)) and use log2 counts.
        assert (d + 1)*(ell//2) + 2 < b
        assert 1 + ell**2 + 2*d + 2 < b
        k, h = g//ell, (ell - 2)*g//ell
        assert t*ell <= M*(h - k + 1)*(ell - 1)
        assert b + d*(ell//2) + 1 + a + 1 < min(k//ell, g - h)
        print("ell", ell, "gate cost per million", 10**6*gates//s,
              "payload cutoff per million", 10**6*t//(s*ell))


def subcubes(n):
    points = range(1 << n)
    for specification in product((-1, 0, 1), repeat=n):
        yield sum(1 << x for x in points
                  if all(v == -1 or v == (x >> j & 1)
                         for j, v in enumerate(specification)))


def toy_family():
    # Two alternating labels, plus an extra unused payload bit. Include
    # an additional positive table outside this linear image.
    n = 3
    all_bits = (1 << (1 << n)) - 1
    X = [sum(((z >> (x.bit_count() % 2)) & 1) << x for x in range(1 << n))
         for z in range(8)]
    Y = set(X) | {1}
    cuts = [p for p in subcubes(n) if 2 <= p.bit_count() <= 4]
    assert len(cuts) == 18
    edges = set()
    for p in cuts:
        assert max(Counter(z & p for z in X).values()) == 2
        assert max(Counter(z & ~p for z in X).values()) == 2
        pairs = Counter()
        for i, x in enumerate(X):
            for j, y in enumerate(X):
                mixed = (x & p) | (y & ~p)
                if mixed in Y:
                    pairs[mixed] += 1
                    if i != j:
                        edges.add(tuple(sorted((i, j))))
        assert max(pairs.values()) <= 4
        assert sum(pairs.values()) <= 4 * len(Y)
    disjoint = [(p, q) for p, q in product(cuts, repeat=2) if not p & q]
    for p, q in disjoint:
        for y in Y:
            rows = [i for i, x in enumerate(X) if (x ^ y) & p == 0]
            cols = [i for i, x in enumerate(X) if (x ^ y) & q == 0]
            assert len(rows) * len(cols) <= 4
            edges.update(tuple(sorted((i, j))) for i, j in product(rows, cols) if i != j)
    I = next(subset for size in range(len(X), 0, -1)
             for subset in combinations(range(len(X)), size)
             if edges.isdisjoint(combinations(subset, 2)))
    assert len(I) * (len(X) + 2*len(edges)) >= len(X)**2
    assert len(I) >= 3
    for i, j in product(I, repeat=2):
        for p in cuts:
            assert (((X[i] & p) | (X[j] & ~p)) in Y) == (i == j)
        for p, q in disjoint:
            valid = any((X[i] ^ z) & p == 0 and (X[j] ^ z) & q == 0 for z in Y)
            assert valid == (i == j)
    print("ordered disjoint subcube pairs", len(disjoint))
    # Among any three entries some pair agrees on a two-element set.
    for tri in combinations(I, 3):
        assert max((all_bits ^ (X[i] ^ X[j])).bit_count()
                   for i, j in combinations(tri, 2)) >= 2
    print("common family", len(I), "cuts", len(cuts), "conflict edges", len(edges))
    return n, Y


def merge_checks(n, Y):
    # A failed node supplies zero as a dummy description. A raw test may
    # subsequently succeed. The actual result needs the other flags.
    all_bits = (1 << (1 << n)) - 1
    halves = [sum(1 << x for x in range(1 << n) if x >> i & 1) for i in range(n)]
    projections = {p: {y & p for y in Y} for p in subcubes(n)}
    count = raw_errors = flag_errors = 0
    for order in permutations(range(n)):
        def evaluate(x, p, depth):
            nonlocal flag_errors
            if depth == n:
                label, ok_children = x & p, True
            else:
                split = halves[order[depth]]
                a, aa, _ = evaluate(x, p & split, depth + 1)
                b, bb, _ = evaluate(x, p & ~split, depth + 1)
                label, ok_children = a | b, aa and bb
            raw = label in projections[p]
            propagated = raw and ok_children
            if depth == 0 and ok_children and not raw:
                flag_errors += 1
            assert propagated == ((x & p) in projections[p])
            return (label if raw else 0), propagated, raw

        for x in range(all_bits + 1):
            _, ok, raw = evaluate(x, all_bits, 0)
            assert ok == (x in Y)
            raw_errors += int(raw != ok)
            count += 1
    assert raw_errors and flag_errors
    print("tree inputs", count, "raw-only errors", raw_errors,
          "live-child flag-only errors", flag_errors)


def separator_checks():
    # 0 -> (1,1), 1 -> (0,1), 2 -> (1,0). Fix the number of 1s.
    pairs = 0
    for m in range(1, 7):
        k = max(range(m+1), key=lambda j: comb(m, j)*2**(m-j))
        words = [w for w in product(range(3), repeat=m) if w.count(1) == k]
        assert (m+1) * len(words) >= 3**m
        for x, y in product(words, repeat=2):
            z = tuple(a != 1 and b != 2 for a, b in zip(x, y))
            left = tuple(a == 0 for a in x)
            right = tuple(b == 0 for b in y)
            assert (left == z == right) == (x == y)
            pairs += 1
    print("ternary separator pairs", pairs)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please run with assertions enabled.")
    polynomial_checks()
    bucket_checks()
    finite_parameters()
    merge_checks(*toy_family())
    separator_checks()
