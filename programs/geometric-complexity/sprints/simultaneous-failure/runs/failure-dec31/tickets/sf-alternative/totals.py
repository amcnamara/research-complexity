"""Enumerate missing comparisons and exact totals on small insertion profiles."""
from itertools import product


def probes(r, m):
    for l in range(1, m + 1):
        x = int(r < l)
        yield x, l - 1
        yield x, l


def gap(x, y, s, k):
    return x * (1 - y) if k <= s else (1 - x) * y


def retained_tests():
    count = 0
    for m in range(1, 9):
        for r, s in product(range(m + 1), repeat=2):
            penalty = [sum(gap(x, int(k <= last), s, k)
                           for x, last in probes(r, m))
                       for k in range(1, m + 1)]
            for keep in product((0, 1), repeat=m):
                miss = m - sum(keep)
                w = [u for u, v in zip(penalty, keep) if u and v]
                assert len(set(w)) == len(w)
                assert len(w) + miss >= abs(r - s)
                assert 2 * sum(w) >= len(w) * (1 + len(w))
                if r == s:
                    assert sum(w) == 0
                count += 1
    return count


def total_tests():
    count = 0
    t, m = 2, 3
    for rank in product(range(m + 1), repeat=t):
        for weights in product(range(3), repeat=t*m):
            pay_x = [0] * t
            pay_y = [0] * m
            for i, w in enumerate(weights):
                h, k = divmod(i, m)
                if k + 1 <= rank[h]:
                    pay_x[h] += w
                else:
                    pay_y[k] += w
            for l in range(1, m + 1):
                for last in (l - 1, l):
                    x = [int(r < l) for r in rank]
                    y = [int(k < last) for k in range(m)]
                    paid = sum(a * b for a, b in zip(pay_x + pay_y, x + y))
                    gain = sum(w * x[i // m] * y[i % m] for i, w in enumerate(weights))
                    assert paid == gain
                    count += 1
    return count


if __name__ == "__main__":
    print("ordered rank and erasure tests", retained_tests())
    print("weighted prefix checks", total_tests())
