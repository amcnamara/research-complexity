"""Exact tests of the two mask estimates and the half-unit examples."""
from itertools import product


def words(k):
    return list(product((0, 1), repeat=k))


def rectangle_check(p, m):
    rows = list(product(range(m), range(m), range(2), words(p)))
    cols = list(product(range(p), words(m), words(m)))
    hit_rows = []
    for j, x, y in cols:
        mask = 0
        for i, (a, b, e, u) in enumerate(rows):
            hit = x[a] == u[j] and y[b] == (u[j] ^ e)
            mask += hit << i
            assert 2 * hit + 1 == (
                (x[a] == u[j]) + (y[b] == (u[j] ^ e)) + (x[a] ^ y[b] == e)
            )
        hit_rows.append(mask)
    scale = 2 ** (p + 2*m)
    best = 0
    for subset in range(1, 1 << len(rows)):
        size = subset.bit_count()
        # For each number of columns, the highest counts maximize both tests.
        counts = sorted(((subset & mask).bit_count() for mask in hit_rows), reverse=True)
        ones = 0
        for k, count in enumerate(counts, 1):
            ones += count
            area = size * k
            assert max(0, 2*ones - area)**2 <= area * scale
            best = max(best, ones - 255 * (area - ones))
    assert 8 * best == scale
    return (1 << len(rows)) - 1


def half_test():
    # Scale weights and all entries by 4, with two positive weights of 2.
    n = 0
    for m, p in [(2, 2), (3, 3), (2, 5)]:
        for a, b, e, u in product(range(m), range(m), range(2), words(p)):
            if len(set(u)) == 1:
                continue
            x = [[1] * m for _ in range(2)]
            y = [[1] * m for _ in range(2)]
            for t in range(2):  # represents label u.index(t)
                x[t][a], y[t][b] = 2*(1-t), 2*((1-t) ^ e)
                for bank in (x, y):
                    assert sum(min(v, 2-v) for v in bank[t]) >= 1
            for i, k in product(range(m), repeat=2):
                z = sum(x[t][i]*y[t][k] for t in range(2)) // 2
                if (i, k) == (a, b):
                    assert z == 2*(1-e)
                    z = 2*e
                    if e == 0:
                        slack = z - (x[0][a] + y[0][b] - 2)
                    else:
                        slack = x[1][a] + y[0][b] - z
                    assert slack == -2
                left = x[0][i]+x[1][i]
                right = y[0][k]+y[1][k]
                assert max(0, left+right-4) <= z <= min(left, right)
            n += 1
    return n


if __name__ == "__main__":
    print("row subsets", sum(rectangle_check(*case) for case in [(1, 2), (2, 1), (3, 1)]))
    print("half-unit violations", half_test())
