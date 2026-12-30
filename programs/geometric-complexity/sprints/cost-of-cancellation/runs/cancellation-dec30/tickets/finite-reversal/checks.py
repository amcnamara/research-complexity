"""Fixed finite checks for the strict-sign and wall lemmas. Run without -O."""

from itertools import combinations, combinations_with_replacement, permutations, product
from math import ceil, log, log2, sqrt


def bits(n):
    return product((0, 1), repeat=n)


def record_check(g, n):
    count = 0
    for rows in combinations_with_replacement(product((-1, 0, 1), repeat=g), n):
        cap = max(
            sum(all(a == 0 or a == b for a, b in zip(x, y)) for x in rows)
            for y in product((-1, 1), repeat=g)
        )
        opp = [sum(a * b < 0 for a, b in zip(x, y)) for x in rows for y in rows]
        h = log2(n / cap)
        assert h * h <= 2 * g * sum(opp) / (n * n) + 1e-10
        deficit = g - h
        assert g - 2 * deficit - sqrt(2 * g * deficit * log(2)) <= max(opp) + 1e-10
        count += 1
    print(f"records, length {g}, list size {n}: {count} multisets")


def controls():
    for p, q in [((-1, -7, 0), (-7, -1, 0)), ((-7, -1, 0), (-1, -7, 0))]:
        assert all(a == b == 0 or a < 0 and b < 0 for a, b in zip(p, q))
        assert sum(max(0, 2 * a - b) for a, b in zip(p, q)) == 5
    for u in range(-10, 11):
        assert abs(max(0, u) - max(0, u - 1)) <= 1
        assert max(0, u) + max(0, u - 10) == max(0, u)
    assert max(0, 1 - 1) == 0 < max(0, 1)
    assert max(0, 1) + max(0, 1) != max(0, 1)
    print("matching and bias controls passed")


def basis(n, subset):
    return tuple(int(i in subset) for i in range(n))


def verify_prices(n, scores, winners, bound):
    """Recover actual singleton and pair coefficients and re-evaluate every word."""
    pairs = list(combinations(range(n), 2))
    prices, offsets = [], []
    for f in scores:
        c = f((0,) * n)
        singles = [f(basis(n, [i])) - c for i in range(n)]
        cross = [f(basis(n, ij)) - c - sum(singles[i] for i in ij) for ij in pairs]
        prices.append(singles + cross)
        offsets.append(c)
    assert all(isinstance(a, int) and abs(a) <= bound for w in prices for a in w)
    heights = [f(next(iter(winners))) for f in scores]
    witnesses = set()
    for word in bits(n):
        active = [i for i, a in enumerate(word) if a]
        active += [n + i for i, (j, k) in enumerate(pairs) if word[j] and word[k]]
        values = []
        for i, (w, f) in enumerate(zip(prices, scores)):
            v = offsets[i] + sum(w[j] for j in active)
            assert v == f(word)
            assert v == heights[i] if word in winners else v < heights[i]
            values.append(v - heights[i])
        for i, a in enumerate(values):
            for j, b in enumerate(values):
                if 2 * a - b >= 5:
                    witnesses.add((i, j))
    assert witnesses == set(permutations(range(len(scores)), 2))
    for p, q in permutations(prices, 2):
        assert all(abs(2 * a - b) <= 3 * bound for a, b in zip(p, q))


def switches(first, second, r, mode):
    n = len(first)
    unequal = [i for i in range(n) if first[i] != second[i]]
    common = [i for i in range(n) if i not in unequal]
    double = len(unequal) >= 2 * r
    left = unequal[:r] if double else common[:r]
    right = unequal[r:2*r] if double else []
    indices = [i for i in range(n) if i not in left + right] if double else common[r:]
    guard = r * ceil((7 * n + 1) / r)
    cross = ceil((14 * n * n + 2) / (r * r))

    def term(word, group, target):
        y = [int(word[i] == target[i]) for i in group]
        amount = 1 + (6 + mode) * target[indices[mode]]
        a, l = divmod(amount, r)
        dist = sum(word[i] != target[i] for i in indices)
        j = sum(y)
        return j * a + sum(y[:l]) - j * (r - j) - (guard // r) * j * dist, j

    def score(word):
        base = -(6 + mode) * word[indices[mode]]
        add, j = term(word, left, first)
        if double:
            other, k = term(word, right, second)
            return base + add + other - cross * j * k
        path = [word[i] ^ first[i] for i in unequal]
        return base + add - sum(a != b for a, b in zip(path, path[1:]))

    return score


def wall_check():
    cases = 0
    for r in [1, 2, 3]:
        n = 3 * r + 2
        for dist in range(1, n + 1):
            for start in [(0,) * n, (1,) * n, tuple(i % 2 for i in range(n))]:
                end = tuple(a ^ int(i < dist) for i, a in enumerate(start))
                scores = [switches(start, end, r, i) for i in (0, 1)]
                verify_prices(n, scores, {start, end}, 16 * n * n * 7 // r)
                cases += 1
    print(f"switch constructions: {cases} endpoint pairs at three bank sizes")


def orders(m, k):
    return list(product(permutations(range(1, m + 1)), repeat=k * k * m))


def quadratic(w, order, m, k):
    t = k * m
    y, x = w[:t], w[t:]
    totals = [sum(x[j*m:(j+1)*m]) for j in range(k)]
    value = -(m*m + 1) * sum(y)**2 + sum(a*a for a in totals)
    value -= m * sum(a*b for a, b in combinations(totals, 2))
    for i, s in enumerate(y):
        if s:
            for j in range(k):
                value -= s * sum((2*a-1)*x[j*m+l] for l, a in enumerate(order[i*k+j]))
    return value


def ternary_check():
    m, k, t, b = 2, 2, 4, 8
    arrays = orders(m, k)
    winner_sets = []
    for order in arrays:
        winning = set()
        for w in product((-1, 0, 1), repeat=b):
            p, q = w.count(1), w.count(-1)
            v = quadratic(w, order, m, k) + 2 * (m*m + 1) * w[:t].count(1)
            assert v <= m*m + 1 + 400 * m * ceil(sqrt(b)) * q
            assert 2*v + m*(p-q)**2 <= 32*m*sqrt(b)*(p+q)
            if q == 0 and v == m*m + 1:
                winning.add(w)
        assert len(winning) == t * (1 + k*m)
        winner_sets.append(frozenset(winning))
    assert len(set(winner_sets)) == len(arrays)
    print(f"ternary scores: {len(arrays)} arrays times {3**b} words")


def doubled(order, target):
    def score(word):
        z, path, s = word[:4], word[4:8], word[8]
        diff = tuple(a - b for a, b in zip(z, path))
        v = quadratic(diff, order, 2, 1)
        v += 10 * sum((s - path[i]) * diff[i] for i in range(2))
        v -= 1600 * sum((a - s)*d for a, d in zip(z, diff))
        cut = sum(a != b for a, b in zip((s,) + path, path))
        pin = 0 if target is None else (path[0] if target == 0 else 1 - s)
        return 3 * v - 16 * cut - pin
    return score


def common_zero(order):
    def score(word):
        z, s = word[:4], word[4]
        return 3 * (quadratic(z, order, 2, 1) + 10*s*sum(z[:2]) - 3*(1-s)*sum(z)) - 16*s
    return score


def small_box_check():
    arrays = orders(2, 1)
    for target in (None, 0, 1):
        winners = {(i,)*9 for i in (0, 1) if target is None or i == target}
        verify_prices(9, [doubled(a, target) for a in arrays], winners, 8000)
    verify_prices(5, [common_zero(a) for a in arrays], {(0,)*5}, 100)
    print("signed differences, both pins and common-zero construction passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for these checks")
    record_check(2, 4)
    record_check(3, 3)
    controls()
    wall_check()
    small_box_check()
    ternary_check()
