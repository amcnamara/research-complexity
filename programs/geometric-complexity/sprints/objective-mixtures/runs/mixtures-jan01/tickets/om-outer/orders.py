"""Exact fixtures for the fixed-winner masks in orders.md. No optimization routine."""
from itertools import permutations, product
from math import factorial


def choose2(j):
    return j * (j - 1) // 2


def bit(i):
    return 1 << i


def masks(orders):
    """Consecutive bit pairs are (positive, complement) or (real, dummy)."""
    d, m = len(orders), len(orders[0])
    r = d + 2
    assert 2 * (m + d) <= 3 * r
    rows = []
    for i, j in permutations(range(m), 2):
        sel = sum(bit(2*m + 2*a + (p.index(i) < p.index(j)))
                  for a, p in enumerate(orders))
        rows.append(sel | bit(2*i) | bit(2*j + 1))
    assert len(set(rows)) == m * (m - 1)
    assert all(A.bit_count() == r and A < bit(3*r) for A in rows)
    freq = [sum(bool(A & bit(i)) for A in rows) for i in range(3*r)]
    assert freq == ([m-1] * (2*m) + [choose2(m)] * (2*d)
                    + [0] * (3*r - 2*m - 2*d))
    return rows


def prefix_check(m, d):
    assert 2 * (m + d) <= 3 * (d + 2)
    traces, words = set(), 0
    for orders in product(permutations(range(m)), repeat=d):
        rows = masks(orders)
        trace = []
        for a, p in enumerate(orders):
            for x in product((0, 1), repeat=m):
                V = bit(2*m+2*a) | sum(bit(2*i+1-x[i]) for i in range(m))
                loss = sum(choose2((A & V).bit_count() - 1) for A in rows)
                inv = sum(x[p[i]] < x[p[j]] for i in range(m) for j in range(i+1, m))
                assert loss == 2*inv
                assert (loss == 0) == all(x[i] == (i in p[:sum(x)]) for i in range(m))
                if loss == 0:
                    trace.append((a, x))
                words += 1
        assert len(trace) == (m+1)*d
        traces.add(tuple(trace))
    assert len(traces) == factorial(m)**d
    return len(traces), words


def segment():
    # m=4,d=2,r=4. The endpoint has -1 at (0+, real_0), +1 at
    # (0-, real_0). Its reading is the difference of those mask incidences.
    cases = []
    for p in [(0, 1, 2, 3), (3, 2, 1, 0)]:
        rows = masks([p, (0, 1, 2, 3)])
        prices = [int(bool(A & 1)) - int(bool(A & 2)) if A & bit(8) else 0
                  for A in rows]
        cases.append((rows, prices))
    # Keep all mixtures unnormalized to use integer numerators.
    cases.append((cases[0][0] + cases[1][0], cases[0][1] + cases[1][1]))
    checked = zeros = 0
    for (rows, prices), expected in zip(cases, [-3, 3, 0], strict=True):
        assert sum(prices) == expected
        support = max(0, expected)
        delta = sum(max(0, e) for e in prices) - support
        assert delta == (3 if expected == 0 else 0)
        for s, t, V in product(range(2), range(2), range(bit(12))):
            losses = []
            for A in rows:
                j = (A & V).bit_count()
                raw = t*(1-s) + (s-t)*j + choose2(j)
                assert raw == choose2(s-t+j) and raw >= 0
                losses.append(raw)
            winner = not any(losses)
            seen = False
            for q in (0, 1):
                actual = sum(losses) + support - q*expected
                pure = sum(L + max(0, e) - q*e
                           for L, e in zip(losses, prices, strict=True))
                assert actual == pure - delta >= 0
                assert (actual == 0) == (winner and q*expected == support)
                seen |= actual == 0
                checked += 1
                zeros += actual == 0
            assert seen == winner
    return checked, zeros


if __name__ == "__main__":
    for size in [(2, 2), (3, 3), (4, 2)]:
        print(size, "traces and words", prefix_check(*size))
    print("segment columns and zeros", segment())
