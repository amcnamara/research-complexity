"""Exact finite checks of common.md and prices.md, using only the standard library."""
from itertools import combinations, permutations, product
from math import comb, factorial, gcd


def network(m):
    # Small insertion networks for the checks only.
    return [(i - 1, i) for j in range(1, m) for i in range(j, 0, -1)]


def add(x, y, weight=1):
    assert len(x) == len(y)
    return tuple(a + weight * b for a, b in zip(x, y))


def rank(rows):
    """Exact elimination with primitive integer rows."""
    pivots = {}
    for x in rows:
        while any(x):
            j = next(i for i, v in enumerate(x) if v)
            if j not in pivots:
                pivots[j] = x
                break
            y = pivots[j]
            x = tuple(y[j] * a - x[j] * b for a, b in zip(x, y))
            scale = gcd(*x)
            if scale:
                x = tuple(a // scale for a in x)
    return len(pivots)


def cone(m):
    """lambda_0,...,lambda_m, followed by first comparator slacks."""
    gates = network(m)
    d = len(gates) + m + 1
    eye = [tuple(int(i == j) for i in range(d)) for j in range(d)]
    wires = [tuple(int(i < k <= m) for k in range(d)) for i in range(m)]
    sides = [None] * len(gates)
    for g in reversed(range(len(gates))):
        i, j = gates[g]
        hi, lo, delta = wires[i], wires[j], eye[m + 1 + g]
        wires[i], wires[j] = add(hi, delta, -1), add(lo, delta)
        sides[g] = (delta, add(hi, wires[j], -1))
    return eye[:m + 1], sides, wires


def check_rank(m):
    masses, sides, _ = cone(m)
    n = len(sides)
    slacks = [u for pair in sides for u in pair]
    cols = masses + slacks
    assert rank(cols) == m + 1 + n and rank(slacks) == n + m - 1
    for k in range(len(cols)):
        drop = rank(cols) - rank(cols[:k] + cols[k+1:])
        assert drop == int(k in (0, m))
    if m == 3:
        least = len(cols)
        tested = 0
        for mask in product((0, 1), repeat=len(cols)):
            kept = [v for bit, v in zip(mask, cols) if bit]
            r = rank(kept)
            # Every non-coloop must be killed. The other columns are
            # independent modulo their span, so this lower bound is attained.
            kill = [x for j, x in enumerate(kept)
                    if rank(kept[:j] + kept[j+1:]) == r]
            q = rank(kill)
            ell = len(cols) - len(kept)
            assert r - q == len(kept) - len(kill)
            assert ell + q >= n
            least = min(least, ell + q)
            tested += 1
        assert least == n
        print("exception subsets", tested, "min combined", least)
    print("length", m, "rank", rank(cols), "comparator span", rank(slacks))


def sweep(m):
    """Verify all prefix certificates, blockers and strict comparison words."""
    masses, sides, raw = cone(m)
    gates = network(m)
    n = len(gates)
    d = n + m + 1
    words = set()
    for order in permutations(range(m)):
        # A label's rank determines its membership in each winning prefix.
        pos = [order.index(i) for i in range(m)]
        target = tuple(-k*k if k <= m else 0 for k in range(d))
        for x, k in zip(raw, pos):
            target = add(target, x, 2*k + 1)
        word = 0
        got = (0,) * d
        selected = []
        for g, (i, j) in enumerate(gates):
            a, b = pos[i], pos[j]
            bit = int(a > b)
            word |= bit << g
            chosen = sides[g][bit]
            selected.append(chosen)
            got = add(got, chosen, 2*abs(b-a))
            # On this prefix the two compared binary values differ.
            # A genuine forward trajectory has zero chosen slack and
            # strictly positive opposite slack.
            k = min(a, b) + 1
            x, y = int(a < k), int(b < k)
            gap = (max(x, y) - x, max(x, y) - y)
            assert gap[bit] == 0 and gap[1-bit] == 1
            pos[i], pos[j] = min(a, b), max(a, b)
        assert pos == list(range(m)) and got == target
        # Triangular pivots are enough for every chosen list.
        assert all(abs(v[m+1+g]) == 1 and not any(v[m+1:m+1+g])
                   for g, v in enumerate(selected))
        words.add(word)
    assert len(words) == factorial(m)
    if m == 3:
        # Count exactly which forced words fit an arbitrary (also noncanonical)
        # independent set of d original columns.
        columns = masses + [x for pair in sides for x in pair]
        counts = []
        for basis in combinations(range(len(columns)), d):
            if rank([columns[i] for i in basis]) == d:
                counts.append(sum(all(m + 1 + 2*g + ((w >> g) & 1) in basis
                                      for g in range(n)) for w in words))
        assert max(counts) <= 2**(m+1)
        print("independent bases", len(counts), "largest prefix cover", max(counts))
    print("length", m, "gates", n, "orders", len(words))
    return words


def ties(m):
    masses, sides, raw = cone(m)
    d = len(masses) + len(sides)
    checked = tied = 0
    for price in product((-1, 0, 1), repeat=m):
        for height in product((-1, 0, 1), repeat=m+1):
            H = max(sum(a*b for a, b in zip(price, x)) + height[sum(x)]
                    for x in product((0, 1), repeat=m))
            target = tuple(H - height[k] if k <= m else 0 for k in range(d))
            for x, p in zip(raw, price):
                target = add(target, x, -p)
            for order in permutations(range(m)):
                vals = [(price[i], -order.index(i)) for i in range(m)]
                got = (0,) * d
                for g, (i, j) in enumerate(network(m)):
                    a, b = vals[i], vals[j]
                    got = add(got, sides[g][int(a < b)], abs(a[0]-b[0]))
                    vals[i], vals[j] = max(a, b), min(a, b)
                beta = [H - height[k] - sum(x[0] for x in vals[:k])
                        for k in range(m+1)]
                assert min(beta) == 0
                for v, b in zip(masses, beta):
                    got = add(got, v, b)
                assert got == target
                checked += 1
                tied += int(beta.count(0) > 1 or len(set(price)) < m)
    print("all refinements", checked, "with price or size ties", tied)


def retained(r, h, m):
    blocks = [(i, j, b) for i, j in combinations(range(r), 2)
              if (i, j) != (0, 1) for b in range(m)]
    sets = []
    for extra in combinations(range(2, r), h-2):
        S = {0, 1, *extra}
        sets.append({a for a, (i, j, _) in enumerate(blocks) if i in S and j in S})
    assert len(sets) == comb(r-2, h-2)
    assert set.union(*sets) == set(range(len(blocks)))
    assert not set.intersection(*sets)
    return blocks, sets


def sharing(words):
    r, h, m = 6, 5, 3
    blocks, sets = retained(r, h, m)
    t, u = len(blocks), len(sets[0])
    # One scalar copy of the evaluation matrix in (7), repeated independently
    # in every comparator coordinate. Tests share the original column labels.
    W = [tuple((i+1)**j for j in range(u)) for i in range(t)]
    assert rank(W) == u
    for I in sets:
        assert len(I) == u and rank([W[i] for i in sorted(I)]) == u
    for I, J in combinations(sets, 2):
        assert len(I & J) == (comb(2*h-r, 2)-1)*m
        # Pair dictionary: a bijection of coordinates, identity on overlap.
        bij = {i: i for i in I & J} | dict(zip(sorted(I-J), sorted(J-I)))
        assert set(bij) == I and set(bij.values()) == J
    assert max(sum(i in I for I in sets) for i in range(t))*(r-2) == len(sets)*(h-2)
    print("common quotient", len(sets), "tests", t, "blocks", u, "retained",
          "dimension", u*(len(network(m))+m-1))

    m = 7
    _, sets = retained(r, h, m)
    picked = []
    for w in sorted(words):
        if all((w ^ v).bit_count() > m+1 for v in picked):
            picked.append(w)
        if len(picked) == len(sets):
            break
    assert len(picked) == len(sets)
    costs = [len(sets[i] & sets[j]) * ((picked[i] ^ picked[j]).bit_count() - m - 1)
             for i, j in combinations(range(len(sets)), 2)]
    assert min(costs) > 0
    print("pair comparisons", len(costs), "minimum forced new indices", min(costs))


if __name__ == "__main__":
    check_rank(3)
    check_rank(7)
    sweep(3)
    ties(3)
    sharing(sweep(7))
