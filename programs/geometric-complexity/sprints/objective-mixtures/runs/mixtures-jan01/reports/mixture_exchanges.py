"""Exact checks for exchange averages and the pure-mask upper control."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def layer(k, r):
    return [sum(1 << i for i in s) for s in combinations(range(k), r)]


def verify_kernel(k, r, family):
    labels = layer(k, r)
    # Actual quadratic scores, repeated vertices, and a nonlinear common offset.
    def score(a, z):
        u = ((a & z).bit_count() - 2) ** 2
        v = (a & 5).bit_count() * (a & 10).bit_count()
        return u + (z % 3) * v - 2 * (a & (z >> 1)).bit_count()

    def cost(a, z):
        return max(score(a, v) for v in family) - score(a, z)

    ties = [tuple(z for z in family if cost(a, z) == 0) for a in labels]
    n = sum(len(x) > 1 for x in ties)
    values = [0] * (r + 1)
    cnt = [0] * (r + 1)
    for a, winners in zip(labels, ties):
        for b in labels:
            t = (a ^ b).bit_count() // 2
            values[t] += F(sum(cost(b, z) for z in winners), len(winners))
            cnt[t] += 1
    vals = [x / c for x, c in zip(values, cnt)]
    assert vals[0] == 0
    assert all(c == len(labels)*comb(r, t)*comb(k-r, t) for t, c in enumerate(cnt))
    for h in range(1, r):
        for t in range(h, r+1):
            assert (r*h*(r-h)*vals[t] == r*t*(r-t)*vals[h] + h*t*(t-h)*vals[r])
            assert h*(r-h)*vals[t] >= t*(r-t)*vals[h]
    return sum(cnt), n


def verify_payments(k, r):
    count = 0
    for a in layer(k, r):
        for y, v in product(range(1 << k), repeat=2):
            dist = (a ^ y).bit_count()
            hit = (v & a).bit_count()
            # The other three modes have only nonnegative singleton and pair terms.
            u = v & y
            m = u.bit_count()
            j = (u & a).bit_count()
            free = dist - (v & (a ^ y)).bit_count()
            cross = comb(hit, 2) - comb(j, 2)
            if m >= 3:
                price = 1 + F(2*comb(m-j, 2)+(m-3)*comb(j, 2), m-1)
            elif m == 2:
                price = comb(2-j, 2) + 2-j
            elif m == 1:
                price = 2*(1-j)
            else:
                price = 1
            assert min(free, cross, price) >= 0
            assert price + free + cross == dist + 1-hit+comb(hit, 2)
            count += 1
    return count


if __name__ == "__main__":
    for k, r in [(6, 3), (8, 4), (9, 3), (10, 5)]:
        print(k, r, "ordered pairs and tied anchors", verify_kernel(
            k, r, [0, 1, 7, 11, 42, 51, 20, 30, 50, 27]))
    print("mode 01 entries", sum(verify_payments(k, r)
                                for k, r in [(3, 1), (6, 2), (7, 3)]))
