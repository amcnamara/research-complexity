"""Small, exhaustive diagnostics for the K3 restriction and repair argument.

The finite seed, clique and tree parameters are independent demonstration cases,
not lengths at which an asymptotic lower bound is presumed. Standard library only.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

BITS = (0, 1)


def maj(a, b, c):
    return int(a + b + c >= 2)


def query(a, b, c, z, w):
    return maj(a, z, maj(b[z], w, c[2 * z + w]))


def check_repair():
    checked = Counter()
    for a, b, c in product(BITS, ((0, 0), (0, 1), (1, 1)), product(BITS, repeat=4)):
        d = b[1 - a]
        rank = 2 * a + d
        answer = c[3 - rank]
        assert query(a, b, c, 1 - a, 1 - d) == answer
        for z, w in product(BITS, repeat=2):
            reply = query(a, b, c, z, w)
            for i, proxy in enumerate((z & w, z, z | w), 1):
                assert reply <= proxy if rank < i else reply >= proxy
                checked["comparisons"] += 1
        for tests in product(BITS, repeat=3):
            if any(ans != answer and (rank >= i) != answer
                   for i, ans in enumerate(tests, 1)):
                continue
            left, z, right = tests
            w = (z & left) | (a & right)
            assert query(a, b, c, z, w) == answer
            checked["repair"] += 1
    print("Two-gate cases", dict(checked))


def check_avoidance():
    # Four-wise uniform evaluations, conditioning on 0,1,2 prescribed positions.
    m, k, c = 11, 6, 4
    words = [tuple(sum(a * i**j for j, a in enumerate(coef)) % m
                   for i in range(1, k + 1)) for coef in product(range(m), repeat=c)]
    checks = 0
    for size in (0, 1, 2, 3):
        forbidden = set(range(size))
        for ell in range(3):
            counts = Counter(row[:ell] for row in words if not forbidden.intersection(row))
            for event in product(range(size, m), repeat=ell):
                actual = Fraction(counts[event], m**(c - ell))
                ideal = Fraction(m - size, m)**(k - ell)
                gap = comb(k - ell, c // 2) * Fraction(size, m)**(c // 2)
                assert abs(actual - ideal) <= gap
                checks += 1
    print("Avoidance comparisons", checks)


def score(weight, m, k):
    return max(0, min((m + 3) // 4, weight) - 2 * k)


def small_seed():
    # h on F_53 with c=2 and k=5. Nonconstant linear polynomials give
    # all the qualifying supports. The displayed negative has no such support.
    m, k = 53, 5
    supports = {frozenset((a + b * i) % m for i in range(1, k + 1))
                for a in range(m) for b in range(1, m)}
    high_no = {0, 1, 2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18,
               25, 26, 27, 29, 30, 31, 32}
    low_yes = set(range(1, 6))
    width = score(m, m, k)
    for ans, lo, hi in [(0, set(), high_no), (1, low_yes, set(range(m)))]:
        assert lo <= hi
        for data, expected in [(lo, 0), (hi, width)]:
            assert int(any(p <= data for p in supports)) == ans
            assert score(len(data), m, k) == expected
    assert len(high_no) * 8 >= 3 * m
    # Tiny HC with w=40. The 20-clique avoids the eight dummy vertices.
    # A graph consisting only of the dummy clique has maximum clique size 8.
    assert score(comb(8, 2), m, k) == width > 0
    print("Seed supports", len(supports), "score width", width)
    return width


def pair(total, period):
    a = int(total >= 2 * period)
    b = (int(total >= 3 * period), int(total >= period))
    return a, b


def tree_two(width):
    # State = (answer, score). The same four states are attainable with
    # one chosen literal in each seed and one unmeasured root edge.
    states = tuple(product(BITS, (0, width)))
    low, high = (0, 0), (1, width)
    signs = Counter()
    control = 0
    for row in product(states, repeat=7):
        x, y, root = row[:3], row[3:6], row[-1]
        answer = maj(maj(*(s[0] for s in x)), maj(*(s[0] for s in y)), root[0])
        a, b = pair(sum(s[1] for s in row), 2 * width)
        d = b[1 - a]
        assert 2 * a + d == sum(s[1] for s in row) // (2 * width)
        # The positive control computes the majority tree of seven literals.
        # All three tests are that same circuit. Try every illegal reply.
        for bit in BITS:
            reply = answer if a != answer and d != answer else bit
            assert maj(a, answer, maj(b[answer], answer, reply)) == answer
            control += 1

    for first, second in product(BITS, repeat=2):
        top = (1 - first, first * width)
        inner = (1 - second, second * width)
        for live in states:
            block = (high, live, inner) if second else (live, low, inner)
            x, y = ((high,) * 3, block) if first else (block, (low,) * 3)
            row = x + y + (top,)
            a, b = pair(sum(s[1] for s in row), 2 * width)
            assert (a, b[1 - a]) == (first, second)
            assert maj(maj(*(s[0] for s in x)), maj(*(s[0] for s in y)), top[0]) == live[0]
            signs[first, second] += 1
    # Ignoring the first complemented wire misroutes the second test.
    assert pair(width * 2, width * 2) == (0, (0, 1))
    print("Mismatch branches", dict(signs), "easy control", control)


def check_crossing():
    checks = 0
    for bins, d, width in product((2, 4, 8), range(1, 7), range(1, 7)):
        period = d * width
        for r in range(1, bins * d):
            for a in range((bins * d - 1 - r) * width + 1):
                # Largest allowed integer drift tests every smaller one too.
                t = (r * width - period) // 2
                if t < 0:
                    continue
                i = (a + t) // period + 1
                assert 1 <= i < bins and a + t < i * period <= a + r * width - t
                checks += 1
    print("Crossings at largest drift", checks)


def check_or():
    # Endpoints of scores suffice for the upper check because every omitted
    # group leaves at most D-1 inputs. Also enumerate all intermediate scores.
    calls = 0
    for d, width in [(2, 4), (4, 1)]:
        for g in range(1, d):
            r = d - 1 + g
            for row in product(tuple(product(BITS, range(width + 1))), repeat=r):
                results = []
                for start in (0, g):
                    data = row[:start] + ((0, 0),) * g + row[start+g:]
                    a, b = pair(sum(s[1] for s in data), d * width)
                    assert a == b[1 - a] == 0
                    results.append(any(s[0] for s in data))
                    calls += 1
                assert any(results) == any(s[0] for s in row)
    print("OR projection calls", calls)


def child_queries():
    checks = 0
    for d, width in [(2, 4), (4, 1), (8, 2)]:
        # Fix X high, HC low. Test every candidate pair of child scores,
        # fresh score, and Boolean answer triple, even unachievable ones.
        low, high = 0, (d - 1) * width
        for left, right, fresh in product(range(high + 1), range(high + 1), range(width + 1)):
            cases = ((left, low, width), (low, right, width), (high, low, fresh))
            for query_scores in cases:
                total = (2 * d - 1) * width + sum(query_scores)
                a, b = pair(total, d * width)
                assert (a, b[1 - a]) == (1, 0)
            for x, y, h in product(BITS, repeat=3):
                outputs = maj(x, 0, 1), maj(0, y, 1), maj(1, 0, h)
                assert outputs == (x, y, h)
                assert maj(1, maj(*outputs), 0) == maj(x, y, h)
                checks += 1
    print("Full-child triples", checks)


def check_dense():
    # Independent minimization of the deletion cost below the cut.
    checks = 0
    for m, k in [(53, 5), (83, 8), (167, 11)]:
        top, dense = (m + 3) // 4, (3 * m + 7) // 8
        width, slack = top - 2 * k, dense - top
        assert width > 0
        cost = {0: 0}
        for r in range(1, 16):
            nxt = {}
            for total, spent in cost.items():
                for weight in range(dense + 1):
                    v = total + score(weight, m, k)
                    price = spent + dense - weight
                    nxt[v] = min(nxt.get(v, price), price)
            cost = nxt
            for d in range(1, r + 1):
                best = min(price for v, price in cost.items() if v < d * width)
                assert best >= (r - d) * width + slack + 1
                checks += 1
    print("Dense deletion minima", checks)


if __name__ == "__main__":
    assert __debug__
    check_repair()
    check_avoidance()
    tree_two(small_seed())
    check_crossing()
    check_or()
    child_queries()
    check_dense()
