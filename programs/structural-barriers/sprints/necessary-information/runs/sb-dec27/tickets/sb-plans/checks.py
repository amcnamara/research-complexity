"""Finite arithmetic checks for the resampling, advice and feedback arguments."""
from fractions import Fraction as Q
from functools import cache
from itertools import product

# Index by w then by l=00,10,01,11. Differences are xor in these coordinates.
Z = range(8)
T = (0, 1, -1, 0) * 2


def atom(i):
    return ((8, 1) if i % 4 == 0 else (2, 4))[i // 4]


K = [[Q(atom(i ^ j), 27) for j in Z] for i in Z]
M = [[p / sum(row[:4]) for p in row[:4]] for row in K]


def check_marking():
    # The sign pair and the refreshed c use atom labels u and c2.
    count = 0
    for k in (1, 2, 7, 17):
        d = Q(1, 1 + 3**k)
        r0 = 4 * d**2
        for t in (Q(1, 1024), Q(1, 3), Q(1)):
            for o, c2 in product(range(4), range(2)):
                weights = []
                for z in Z:
                    j = (o ^ (z % 4)).bit_count()
                    p = d**j * (1 - d)**(2 - j)
                    residual = (p - r0 / 4) / (1 - r0)
                    assert 0 <= residual <= 1
                    refresh = r0 / 4 + (1 - r0) * residual
                    match = int(z // 4 == c2)
                    w = p * ((1 - t) * match + t / 2)
                    assert w == (1 - t) * match * p + t * refresh / 2
                    assert w == Q(1, 4) * Q(1, 2) * 8 * w
                    weights.append(w)
                    count += 1
                assert sum(weights) == 1
    print(count, "mixture and restoration atoms passed")


def check_tables():
    max_j = max_diff = 0
    for signs in product((-1, 1), repeat=8):
        j72 = [sum(signs[z] * T[z ^ x] * (64 if (z ^ x) < 4 else 80)
                   for z in Z) for x in Z]
        assert sum(j72) == 0
        max_j = max(max_j, max(map(abs, j72)))
        for y in Z:
            residuals = [72 * signs[x] * T[x ^ y] - j72[x] for x in Z]
            assert sum(atom(x ^ y) * residuals[x] for x in Z) == 0
            max_diff = max(max_diff, max(map(abs, residuals)))
    assert max_j == 72 * 4 and max_diff == 72 * 5
    print("256 decision tables passed, sharp magnitudes", max_j // 72, max_diff // 72)


def send(p, matrix):
    return [sum(a * b for a, b in zip(p, col)) for col in zip(*matrix)]


@cache
def log_bounds(x):
    assert x > 0
    u = (x - 1) / (x + 1)
    m = 28
    s = 2 * sum(u**(2 * j + 1) / (2 * j + 1) for j in range(m))
    tail = 2 * abs(u)**(2 * m + 1) / ((2 * m + 1) * (1 - u*u))
    return s - tail, s + tail


def divergence(p):
    assert sum(p) == 1 and min(p) > 0
    return tuple(sum(x * log_bounds(len(p) * x)[j] for x in p) for j in (0, 1))


def gap(p):
    a, b = divergence(send(p, K)), divergence(send(p, M))
    return a[0] - b[1], a[1] - b[0]


def check_feedback():
    assert all(sum(row) == 1 for row in K + M)
    p = [Q(x, 108) for x in (14, 21, 7, 14, 13, 26, 0, 13)]
    assert send(p, M) == [Q(1, 4)] * 4
    assert sum(p[i] * T[i] for i in Z) == Q(10, 27)
    assert sum(p[i] * T[i] * (-1)**(i // 4) for i in Z) == -Q(1, 9)
    assert all((p[i] + p[(i & 4) + (0, 2, 1, 3)[i % 4]]) / 2 ==
               Q(14 - i // 4, 108) for i in Z)
    a = [Q(int(i == 0)) for i in Z]
    b = [Q(0)] * 4 + [Q(1, 4), Q(1, 2), Q(0), Q(1, 4)]
    g0, ga, gb = gap(p), gap(a), gap(b)
    g1 = tuple((14 * ga[j] + 13 * gb[j]) / 27 for j in (0, 1))
    k = divergence([Q(14, 27), Q(13, 27)])
    assert g1[1] < 0 < k[0] <= k[1] < g0[0]
    assert (Q(1, 81) + Q(1, 100)) * Q(10, 27)**2 - k[1] > Q(2379, 10**6)
    bounds = ((g0[0] - k[1]/2) / (g0[1] - g1[0]),
              (g0[1] - k[0]/2) / (g0[0] - g1[1]))
    for name, (lo, hi) in zip(("g(p)", "g(atom)", "g*", "kappa", "mix"),
                              (g0, ga, g1, k, bounds)):
        assert 0 <= hi - lo < Q(1, 10**11)
        print(name, float((lo + hi) / 2))


def check_flag():
    masses = [Q(2, 9), Q(5, 9), Q(2, 9)]
    event = Q(1, 2) * (1 - sum(x*x for x in masses))
    signed = sum(masses[a] * masses[b] * (a-b) for a, b in product(range(3), repeat=2))
    assert event == Q(8, 27) and signed == 0
    print("one flag, limiting joint change", event, "signed change", signed)


if __name__ == "__main__":
    check_marking()
    check_tables()
    check_feedback()
    check_flag()
