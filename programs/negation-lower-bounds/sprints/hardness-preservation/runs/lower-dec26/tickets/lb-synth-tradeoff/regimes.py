"""Structural checks for the scale choices, selector copies and two false transfers."""

from itertools import combinations, product
from math import comb, isqrt


def ceil_div(a, b):
    return (a + b - 1) // b


def packing(v, m):
    h = m // 3
    r = ceil_div(v, 8*m)
    s = ceil_div(v, 8)
    for k in (v // 2, (v+1) // 2):
        assert k >= h + 1 and 3*h*r + s + k - h - 1 <= v
    assert comb(v, 2) <= 32*m*r*s
    return r*s


def regimes():
    lengths = tests = prices = bad = 0
    for v in [*range(24, 257), *(2**j+d for j in (10, 15, 25, 50, 100, 256, 1024)
                               for d in (-1, 0, 1))]:
        N = comb(v, 2)
        L = N.bit_length() - 1
        H = L - (L.bit_length() - 1)
        if v <= 256:
            for m in range(3, v//8 + 1):
                packing(v, m)
                lengths += 1
        for n in (N, 8*v*v, 8*(v+1)**2 - 1):
            assert N <= n <= 32*N and (n == N or isqrt(n//8) == v)
            for q in sorted({0, L//2, L//2 + 1, (3*L)//4, L, L+1, H, H-1,
                             max(0, H-10), max(0, H-H.bit_length())}):
                for factor, multiple in ((32, 1), (192, 6)):
                    m = min(v//8, N // (factor * 2**q))
                    assert min(v*2**q, N) < 192 * (m+1) * 2**q
                    if m >= 3:
                        assert packing(v, m) >= multiple * 2**q
                        if factor == 192:
                            charged = max(0, ceil_div(N, 3) - 3)
                            P = 1024 * (n+1) * 2**q
                            cost = P * (charged + q + 1) + 40 * (P + 1)**3 + 6
                            assert cost < (charged+3)**74
                            prices += 1
                    tests += 1

    # At q = log v the exact schedule can fail the sufficient vote test,
    # and an ambient K3 length substituted for N can even lose the exact one.
    for q in (10, 12, 15, 20, 30, 64, 128, 512):
        v = 1 << q
        N, n = comb(v, 2), 8*v*v
        exact = min(v//8, N//(32*v))
        vote = min(v//8, N//(192*v))
        wrong = min(v//8, n//(32*v))
        assert exact == v//64 - 1 and wrong == v//8
        assert v <= packing(v, exact) == 9*v//8 <= 6*(v-1)
        assert packing(v, vote) >= 6*v
        assert packing(v, wrong) == v//8 < v
        bad += 1
    print("lengths", lengths, "budgets", tests, "vote estimates", prices,
          "pairs of failed transfers", bad)


def clone():
    # Three ordinary vertices, two groups and two centers. Enumerate the
    # full witness supports without assuming where the center is taken.
    checked = excluded = 0
    for edge_mask in range(8):
        edges = {e for j, e in enumerate(combinations(range(3), 2)) if edge_mask >> j & 1}
        for h in range(1, 4):
            def clique(xs):
                return all(pair in edges for pair in combinations(xs, 2))

            if any(clique(xs) for xs in combinations(range(3), h+1)):
                # At the all-zero input this clique survives without a center.
                excluded += 1
                continue
            target = {sum(1 << (3*(2*g+j)+i) for i in xs)
                      for g, j in product(range(2), repeat=2)
                      for xs in combinations(range(3), h) if clique(xs)}
            observed = set()
            for vertices in combinations(range(8), h+1):
                support = 0
                for a, b in combinations(vertices, 2):
                    if a >= 6:
                        break  # two centers
                    g, i = divmod(a, 3)
                    if b >= 6:
                        support |= 1 << (3*(2*g+b-6)+i)
                    elif g != b//3 or (i, b % 3) not in edges:
                        break
                else:
                    observed.add(support)
            assert observed == target
            checked += 1
    assert excluded > 0 and checked > 0
    print("fixed graphs and heights", checked, "center-free faults", excluded)


if __name__ == "__main__":
    regimes()
    clone()
