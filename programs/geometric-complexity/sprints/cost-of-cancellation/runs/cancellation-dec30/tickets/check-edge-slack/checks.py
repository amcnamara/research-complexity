"""Exact tests of the two statements. Only the standard library is needed."""
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial


def table(m, t):
    edges = list(combinations(range(m), 2))
    rows = [(e, sig) for e in edges for sig in range(1 << t)]
    cols = [(i, s) for i in range(t) for s in range(1 << m)]
    return edges, rows, cols


def sign(s, x):
    return 1 if s >> x & 1 else -1


def hit(row, col):
    e, sig = row
    i, s = col
    side = sig >> i & 1
    return int(sign(s, e[side]) == 1 and sign(s, e[1 - side]) == -1)


def exhaustive(m, t):
    """All orders, keeping a separate maximizing prefix for every column."""
    _, rows, cols = table(m, t)
    scale = 10 * (1 << (m + t))
    increments = [[10 * hit(r, c) - 9 for c in cols] for r in rows]
    best = count = 0
    for order in permutations(increments):
        net = [0] * len(cols)
        peak = [0] * len(cols)
        for row in order:
            for k, a in enumerate(row):
                net[k] += a
                if net[k] > peak[k]:
                    peak[k] = net[k]
        best = max(best, sum(peak))
        count += 1
    assert count == factorial(len(rows)) and 0 < best <= 2 * scale
    print(f"m={m} t={t}: {count} orders, maximum {Fraction(best, scale)}")
    return count


def inspect_order(m, t, edges, rows, cols):
    """Use signed counts in place of probabilities, and every subset as a cut."""
    subsets = 1 << m
    K = 1 << (t - 1)
    assert len(set(rows)) == len(edges) * 2 * K == len(rows)
    count = {e: 0 for e in edges}
    bias = {e: [0] * t for e in edges}
    cut = {s: [sign(s, a) * sign(s, b) for a, b in edges] for s in range(subsets)}
    net, peak, charges = ([0] * len(cols) for _ in range(3))
    for j, (e, sig) in enumerate(rows, 1):
        count[e] += 1
        for i in range(t):
            bias[e][i] += sign(sig, i)
        # A single slice, converted to counts by multiplication by 2K.
        energy = sum(b*b for b in bias[e])
        assert energy <= count[e] * (2*K - count[e])
        assert energy**2 <= 6*K * count[e]**3
        weights = [[abs(bias[f][i]) for f in edges] for i in range(t)]
        second = [0] * t
        fourth = [0] * t
        positives = 0
        for k, (i, s) in enumerate(cols):
            net[k] += 10 * hit((e, sig), (i, s)) - 9
            peak[k] = max(peak[k], net[k])
            z = sum(a*b for a, b in zip(weights[i], cut[s], strict=True))
            if net[k] > 0:
                assert 3*j < -5*z
                charges[k] += 1
                positives += 1
            assert peak[k] <= charges[k]
            second[i] += z*z
            fourth[i] += z**4
        for i, values in enumerate(weights):
            h = sum(a*a for a in values)
            assert second[i] == subsets * h
            assert fourth[i] <= 15 * subsets * h*h
        assert sum(second) <= subsets * 2*K*j
        assert sum(second)**2 <= subsets**2 * 6*K*j**3
        assert sum(fourth) <= subsets * 15*K*K*j*j
        q = Fraction(9 * positives, 50 * K * subsets)
        assert 2*K*j*q*q <= 3 and j*q <= 1 and 6*j*j*q <= 125*K
    assert sum(peak) <= sum(charges) <= 2 * 10 * (1 << t) * subsets
    return Fraction(sum(peak), 10 * (1 << t) * subsets)


def hostile_orders(m, t):
    edges, rows, cols = table(m, t)
    half = m // 2
    # First all orientations at an edge. Then match coordinates across edges,
    # putting a star or a complete bipartite block first.
    by_star = sorted(rows, key=lambda r: (0 not in r[0], r[1], r[0]))
    by_block = sorted(rows, key=lambda r: (not (r[0][0] < half <= r[0][1]), r[1], r[0]))
    by_bits = sorted(rows, key=lambda r: (r[1].bit_count(), r[1], r[0]))
    scores = [inspect_order(m, t, edges, order, cols)
              for order in (rows, by_star, by_block, by_bits)]
    print(f"m={m} t={t}: every prefix checked, scores", *scores)

def factor_test():
    """One tied order per product. Include very large values only on ones."""
    m, t = 4, 2
    edges, rows, cols = table(m, t)
    factors = []
    for e in edges:
        for i in range(t):
            for side in (0, 1):
                a = [int(f == e and sig >> i & 1 == side) for f, sig in rows]
                b = [int(j == i and sign(s, e[side]) > sign(s, e[1-side]))
                     for j, s in cols]
                for part in (Fraction(1, 3), Fraction(2, 3)):
                    factors.append((a, [part * x for x in b]))
    # An extra term uses two distinct positive row weights. One column is
    # supported on ones, and the empty subset is a zero column.
    a = [1 + sig if e == edges[0] and sig % 2 == 0 else 0 for e, sig in rows]
    factors.append((a, [2**80 if c == (0, 1) else Fraction(1, 16) if c == (0, 0)
                        else 0 for c in cols]))
    # Thresholds for this product have to cope with equal positive weights too.
    factors.append(([int(e == edges[0] and sig % 2 == 0) for e, sig in rows],
                    [int(c == (0, 1)) * 2**81 for c in cols]))
    x = [[0] * len(cols) for _ in rows]
    caps = [[0] * len(cols) for _ in rows]
    score = 0
    for a, b in factors:
        order = sorted(range(len(rows)), key=lambda u: -a[u])
        budget = 0
        for y, c in enumerate(cols):
            prefix = maximum = value = 0
            levels = []
            for u in order:
                d = 10 * hit(rows[u], c) - 9
                prefix += d
                maximum = max(maximum, prefix)
                term = a[u] * b[y]
                digit = min(term, 1)
                levels.append(digit)
                x[u][y] += term
                caps[u][y] += digit
                value += d * digit
            assert levels == sorted(levels, reverse=True) and value <= maximum
            score += value
            budget += maximum
        assert budget <= 20 * (1 << (t+m))
    excess = zeros = 0
    for u, r in enumerate(rows):
        for y, c in enumerate(cols):
            assert hit(r, c) <= caps[u][y] <= x[u][y]
            if not hit(r, c):
                excess += x[u][y]
                zeros += 1
    total = len(rows) * len(cols)
    assert zeros * 4 == 3 * total and max(map(max, x)) > 2**80
    delta = Fraction(excess, zeros)
    assert 0 < delta < Fraction(1, 54)
    assert Fraction(1, 40) - 27*delta/40 <= score / (10*total)
    assert score / (10*total) <= Fraction(2*len(factors), t*len(edges))
    print("Caps with ties and overpayment verified, conditional excess", delta)


if __name__ == "__main__":
    assert sum(exhaustive(m, t) for m, t in [(2, 1), (2, 2), (2, 3), (3, 1)]) == 41066
    for dims in [(2, 9), (4, 3), (7, 4)]:
        hostile_orders(*dims)
    factor_test()
