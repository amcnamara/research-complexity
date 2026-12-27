"""Finite adverse checks for the full Boolean Index range statement.

All sizes are counts on the ambient cube. No floating point or sampling.
"""
from itertools import combinations, product


def masks(n):
    """All Boolean subcubes as (support, integer bit set of words)."""
    for support in range(1 << n):
        for value in range(1 << n):
            if value & ~support == 0:
                yield support, sum(1 << z for z in range(1 << n)
                                   if z & support == value)


def competing_answers():
    # On the six edges of K4, answer any wrong vertex. Charge only vertex 0.
    edges = list(combinations(range(4), 2))
    stars = [sum(1 << i for i, pair in enumerate(edges) if v in pair)
             for v in range(4)]
    answers = [sum(1 << z for z in range(64)
                   if (z & star).bit_count() % 2 != (v == 0))
               for v, star in enumerate(stars)]
    sizes = {sum((a >> z) & 1 for a in answers) for z in range(64)}
    assert sizes == {1, 3}
    cubes = {c: s.bit_count() for s, c in masks(6) if s.bit_count() <= 3}
    good = {c for c in cubes if any(c & ~a == 0 for a in answers)}
    assert len(cubes) == 233 and len(good) == 16
    assert {cubes[c] for c in good} == {3}
    assert sum(any(c & (1 << z) for c in good) for z in range(64)) == 64
    # If a width-3 proof exists, a last non-good node must have two good
    # children covering it, even allowing arbitrarily enlarged children.
    bad = cubes.keys() - good
    assert (1 << 64) - 1 in bad
    assert all(c & ~(a | b) for c in bad for a in good for b in good)
    print("K4: 16 terminal cubes, 217 nonterminal, no first width-3 inference")


def correlated():
    # Each table block at address j excludes the three-bit word j.
    rows = list(product(range(4), repeat=3))
    diagonal = [(j, j, j) for j in range(4)]
    tables = [y for y in product(range(8), repeat=4) if all(y[j] != j for j in range(4))]
    assert len(tables) == 2401 and 2 * len(tables) > 8**4
    assert all({x[i] for x in diagonal} == set(range(4)) for i in range(3))
    images = {x: {sum(y[x[i]] & (1 << i) for i in range(3)) for y in tables}
              for x in rows}
    assert set.union(*(images[x] for x in diagonal)) == set(range(8))
    assert all(images[x] == set(range(8)) - {x[0]} for x in diagonal)
    assert all(len(images[x]) == 8 for x in rows if x not in diagonal)
    # For a joint prescription on three coordinates, mass 1/4 exceeds 2^-3.
    assert 1 * 2**3 > len(diagonal)
    print("Correlated control: 2401/4096 columns, 0/4 diagonal, 60/64 total full-range rows")


def restrictions():
    # Half-free restriction on four bits. Its weight in units of 1/256
    # is 2^(number of stars). Check every possible first-hit region.
    cube = list(masks(4))
    weighted = [(c, 1 << (4 - s.bit_count())) for s, c in cube]
    assert len(weighted) == 81 and sum(w for _, w in weighted) == 256
    for region in range(1 << 16):
        q = sum(w for c, w in weighted if c & region)
        assert q*q * 16 >= region.bit_count() * 256**2
    print("Half-free restrictions: all 65536 regions passed the square bound")


def first_forced():
    # All ordered triples of width-at-most-two cylinders, including repeats
    # and true terms. A final default is implicit. Encode each possible first
    # hit by its forced restriction and the positions filled in its term.
    cubes = list(masks(3))
    terms = [(s, c) for s, c in cubes if s.bit_count() <= 2]
    full = (1 << 8) - 1
    checked = 0
    for rules in product(terms, repeat=3):
        seen, pairs = {}, 0
        remaining = full
        for i, (s, c) in enumerate(rules):
            hits = remaining & c
            remaining &= ~c
            for fixed, region in cubes:
                if not hits & region:
                    continue
                code = region & c
                first = next(k for k, (_, term) in enumerate(rules) if code & ~term == 0)
                assert first == i
                mark = tuple(j for j, pos in enumerate(k for k in range(3) if s >> k & 1)
                             if not fixed >> pos & 1)
                assert (code, mark) not in seen
                seen[code, mark] = i, region
                pairs += 1 << (3 - fixed.bit_count())
        assert pairs <= 3**2 * 4**3
        checked += 1
    print("First forced term:", checked, "ordered lists passed injectivity and mass checks")


def covers():
    # Intersect with the parent. Every binary product cover of a 3 by 3
    # parent must have an option retaining half on each side.
    sides = list(range(8))
    cases = 0
    for a, b, c, d in product(sides, repeat=4):
        if all((a >> i & b >> j & 1) or (c >> i & d >> j & 1)
               for i, j in product(range(3), repeat=2)):
            cases += 1
            assert any(min(x.bit_count(), y.bit_count()) >= 2
                       for x, y in ((a, b), (c, d)))
    print("Product covers:", cases, "ordered covers passed both half thresholds")


def merge():
    # z[0] is the required answer. Indices start at zero. Each of the two
    # parents shares the same middle node, dropping position 1 for position 2.
    rows = set(product(range(2), repeat=3))
    cols = set(product(range(4), repeat=3))

    def word(x, y):
        return tuple(y[i] >> x[i] & 1 for i in range(3))

    def box(test):
        return {x for x in rows if test(x)}, cols

    nodes = {"root": (rows, cols), "M": box(lambda x: x[2] == 0)}
    edges = {"root": ("P0", "P1"), "M": ("T0", "T1")}
    for b in range(2):
        nodes[f"P{b}"] = box(lambda x: x[1] == b)
        nodes[f"W{b}"] = box(lambda x: x[2] == 1 or x[0] == b)
        nodes[f"T{b}"] = box(lambda x: x[0] == b)
        edges[f"P{b}"] = "M", f"W{b}"
        edges[f"W{b}"] = "T0", "T1"
        edges[f"T{b}"] = f"L{b}0", f"L{b}1"
        for v in range(2):
            nodes[f"L{b}{v}"] = nodes[f"T{b}"][0], {y for y in cols if y[0] >> b & 1 == v}

    rect = {key: set(product(a, b)) for key, (a, b) in nodes.items()}
    for key, pairs in rect.items():
        if key in edges:
            l, r = edges[key]
            assert pairs <= rect[l] | rect[r]
        else:
            assert all(word(x, y)[0] == int(key[-1]) for x, y in pairs)
    for b in range(2):
        parent = rect[f"P{b}"]
        assert parent & rect["M"] & rect[f"W{b}"]
        assert rect["M"] - parent
        # For either old bit, the same row realizes both new bits. The
        # stored child cell also has completions contradicting the old bit.
        for v in range(2):
            x = (0, b, 0)
            allowed = {y for y in cols if word(x, y)[1] == v}
            assert {word(x, y) for y in allowed} == {
                (first, v, new) for first in range(2) for new in range(2)}
            for new in range(2):
                assert {word(u, y) for u, y in rect["M"] if word(u, y)[2] == new} == {
                    (first, old, new) for first in range(2) for old in range(2)}
    print("Merge:", len(rect), "nodes, 4 incoming cells, 2 reused cells")


def endpoint():
    # K=1, n a power of two. Compare at the least integer m satisfying
    # the stated hypothesis by taking t-th powers on both sides.
    for log_n, t, d in ((0, 1, 1), (0, 1, 128), (12, 257, 1),
                        (12, 11, 137), (1024, 71, 11), (200, 256, 256)):
        assert t <= 1 << log_n
        r = 4 * (log_n + 1 + 9*t + 3*d + 8)
        target = (192 * (log_n + 1 + t + d))**t << d
        lo, hi = 0, 1 << ((target.bit_length()+t-1)//t)
        while lo+1 < hi:
            mid = (lo+hi)//2
            if mid**t < target:
                lo = mid
            else:
                hi = mid
        assert (hi-1)**t < target <= hi**t
        assert r**t * 2**(d+2) <= hi**t
        assert r >= 4 * (max(1, log_n) + 2 + 3*(d+2+3*t))
        assert (1 << d) * 4 == 1 << (d+2)
        if log_n == 1024:
            assert hi < 1 << log_n
    print("Endpoint: 6 exact integer parameter cases passed")


if __name__ == "__main__":
    competing_answers()
    correlated()
    restrictions()
    first_forced()
    covers()
    merge()
    endpoint()
