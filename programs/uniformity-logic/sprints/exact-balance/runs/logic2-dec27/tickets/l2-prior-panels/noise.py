"""Exact controls for the metric and density comparison in sources.md."""
from fractions import Fraction as F
from itertools import product


def product_distance(x, y):
    # All ordered triples with replacement. Each input is a truth table.
    pairs = tuple(zip(x, y))
    hits = sum((sum(a for a, _ in s) >= 2) != (sum(b for _, b in s) >= 2)
               for s in product(pairs, repeat=3))
    return F(hits, len(pairs)**3)


def majority(p):
    return p*p*(3-2*p)


def compare():
    half, quarter = F(1, 2), F(1, 4)
    count = 0
    for x, y in product(product((0, 1), repeat=6), repeat=2):
        p, r = F(sum(x), 6), F(sum(y), 6)
        d = F(sum(a != b for a, b in zip(x, y)), 6)
        if p == r == half:
            assert product_distance(x, y) == d*(3 - 3*d + 2*d*d)/2
        if p == r and 0 < p < 1:
            eps = d/(2*p*(1-p))
            if eps <= 1:
                for u, v in product((0, 1), repeat=2):
                    prob = p if u else 1-p
                    target = p if v else 1-p
                    actual = F(sum((a, b) == (u, v) for a, b in zip(x, y)), 6)
                    assert actual == prob*((1-eps)*(u == v) + eps*target)
        if all(a <= b for a, b in zip(x, y)):
            assert product_distance(x, y) == majority(r) - majority(p)
        count += 1
    print("all word pairs", count)
    m = quarter
    for _ in range(6):
        m = majority(m)
    assert 2*m < F(1, 1 << 32)
    print("quarter-density upper bound after six levels below 2^-32")


def and_tree():
    for b in range(3, 9):
        q, p = 1 << b, F(1, 2)
        # Independent samples of two balanced words with disagreement 1/q.
        both = p*(1 - F(1, q))
        for _ in range(2*b):
            nonlinear = (p*(1-p))**2 / (p*p*(1-p*p))
            assert nonlinear == (1-p)/(1+p) and nonlinear >= F(1, 3)
            p, both = p*p, both*both
        k = q*q
        d = 2*(p-both)
        corr = (both-p*p)/(p*(1-p))
        assert p == F(1, 1 << k)
        assert corr == ((1-F(1, q))**k-p)/(1-p)
        assert d == 2*p*(1-p)*(1-corr)
        assert 0 <= corr <= F(1, 1 << q) and d < F(1, 1 << (k-1))
        print("q", q, "leaves", k, "correlation at most 2^-q, distance below 2^(1-k)")


def mean_exposure():
    # Smaller M than q^5. Only k | h and k <= M enter the identities.
    for k in (4, 8, 16, 32, 64):
        M, h = 2*k, 2*k
        N = M*h
        visits = [[0]*N for _ in range(2)]
        for i in range(M):
            changed = near = 0
            for z in range(N):
                a = i*h + z % h
                b = k*(z//k) + i if i < k else z
                visits[0][a] += 1
                visits[1][b] += 1
                changed += (a % k == 0 or b % k == 0)
                near += (a < h or b < h)
            if i == 0:
                assert changed == near == N
            else:
                assert changed*k <= 2*N
        assert visits == [[M]*N for _ in range(2)]
    print("mean exposure at both positions, five block examples")


if __name__ == "__main__":
    compare()
    and_tree()
    mean_exposure()
