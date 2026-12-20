"""Independent total-only controls. All arithmetic is exact."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def normalized_channel(pair, s, y):
    a, b = pair
    prob = (a, 1-b)[s]
    return prob if y else 1-prob


def raw(n, k, first, second):
    # Direct enumeration of the clean word, retaining only total after readout.
    count = [F(0)]*(n+1)
    for word in combinations(range(n), k):
        i, j = int(0 in word), int(1 in word)
        for x, y in product(range(2), repeat=2):
            count[k-i-j+x+y] += (normalized_channel(first, i, x)
                                  * normalized_channel(second, j, y))
    return [v/comb(n, k) for v in count]


def invert(pair, u, v):
    a, b = pair
    return ((1-b)*u-b*v)/(1-a-b), ((1-a)*v-a*u)/(1-a-b)


def recover(n, first, second, base, toggled):
    a, b = first
    h0, h1, partial = [], [], [F(0)]*(n+1)
    marginal = noisy = F(0)
    for r in range(n):
        marginal += (toggled[r]-base[r])/(a-b)
        noisy += marginal - base[r]
        p, q = invert(first, marginal-noisy, noisy)
        h0.append(p)
        h1.append(q)
        partial[r] += p
        partial[r+1] += q
    clean = [F(0)]*(n+1)
    for r in range(n):
        u = (n-r)*partial[r]-(n-1)*h0[r]
        v = (r+1)*partial[r+1]-(n-1)*h1[r]
        p, q = invert(second, u, v)
        clean[r] += p
        clean[r+1] += q
    return clean


def check_recovery():
    tiny = F(1, 2**321)
    channels = [(F(3, 4), F(0)), (F(0), F(3, 4)),
                (F(1, 3)+tiny, F(1, 3)), (tiny, F(0))]
    cases = 0
    for first, second in product(channels, channels + [(F(0), F(0))]):
        for n in (2, 3, 5, 8):
            for k in range(n+1):
                y = raw(n, k, first, second)
                z = raw(n, k, first[::-1], second)
                assert recover(n, first, second, y, z) == [int(j == k) for j in range(n+1)]
                cases += 1
    return cases


def check_menus():
    n = 5
    up = F(3, 4), F(0)
    down = up[::-1]
    for k in range(n+1):
        assert raw(n, k, up, down) == raw(n, k, down, up)
    # Encode the three settings in the bits of each site signature.
    tested = 0
    for cols in product(range(8), repeat=n):
        i, j = next((i, j) for i, j in combinations(range(n), 2)
                    if cols[i] ^ cols[j] in (0, 7))
        low = int(cols[i] == cols[j])
        for r in range(3):
            assert ((cols[i] >> r) & 1) != (low ^ ((cols[j] >> r) & 1))
        tested += 1
    assert sum(int(i == j) for i, j in product(range(16), repeat=2)) == 16
    return tested


if __name__ == "__main__":
    print("recovered columns", check_recovery())
    print("three-row schedules", check_menus())
