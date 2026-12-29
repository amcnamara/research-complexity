"""Finite checks of the synthetic two-input tables. Run with Python 3.12+."""
from itertools import product


def words(n):
    return product((0, 1), repeat=n)


def bits(v, width):
    return tuple(int(b) for b in format(v, f"0{width}b"))


def pairings(sites):
    if not sites:
        yield ()
        return
    for j in sites[1:]:
        rest = tuple(i for i in sites[1:] if i != j)
        for tail in pairings(rest):
            yield ((sites[0], j),) + tail


ZERO = (0, 1, (0, 0, 0, 0))
S_TAG = ((0, 1, (0, 1, 0, 0)), (0, 1, (1, 0, 0, 0)))
P_TAG = (ZERO, (0, 1, (0, 0, 1, 0)))


def encode(s, p):
    m = len(s)
    w = (m - 1).bit_length()
    assert len(p) == m
    data = []
    for i, j, table in (*s, *p):
        assert 0 <= i < j < m and len(table) == 4
        data.extend(bits(i, w) + bits(j, w) + table)
    return tuple(data)


def records(m, data):
    w = (m - 1).bit_length()
    q = 2 * w + 4
    assert len(data) == 2 * m * q
    for k in range(0, len(data), q):
        i = sum(b << d for d, b in enumerate(reversed(data[k:k+w])))
        j = sum(b << d for d, b in enumerate(reversed(data[k+w:k+2*w])))
        assert 0 <= i < j < m
        yield i, j, data[k+2*w:k+q]


def replay(m, data):
    rows = list(records(m, data))
    s = (0,) * m
    succ, pred = {}, {}
    for v in words(m):
        out = tuple(table[2*v[i] + v[j]] for i, j, table in rows)
        succ[v], pred[v] = out[:m], out[m:]
    assert pred[s] == s and succ[s] != s and pred[succ[s]] == s
    edges = {(v, u) for v, u in succ.items() if pred[u] == v}
    endpoints = {v for v in succ if (pred[succ[v]] == v) != (succ[pred[v]] == v)}
    assert endpoints == ({v for v, _ in edges} ^ {u for _, u in edges})
    other = endpoints - {s}
    if len({v[0] for v in other}) == 1:
        assert sum(v[0] != u[0] for v, u in edges) % 2 == next(iter(other))[0]
    return edges, other


def matched(pairs, x):
    n = len(pairs)
    guards = {k: j for j, pair in enumerate(pairs) for k in pair}
    s = [*S_TAG, *((1, 2+guards[i], (0, 1, b, 0)) for i, b in enumerate(x))]
    p = [*P_TAG, *((2+i, 2+j, (0, 1, 1, 0)) for i, j in pairs), *([ZERO] * n)]
    return encode(s, p)


def assert_slots(base, data, offsets, values):
    expected = list(base)
    for idx, value in zip(offsets, values, strict=True):
        expected[idx] = value
    assert tuple(expected) == data


def rank_mod_two(rows):
    pivots = {}
    for row in rows:
        while row:
            bit = row.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = row
                break
            row ^= pivots[bit]
    return len(pivots)


def rank(table, mask, sites):
    left = [i for i in sites if mask >> i & 1]
    right = [i for i in sites if i not in left]
    rows = [0] * (1 << len(left))
    for word, value in table.items():
        i = sum(word[k] << j for j, k in enumerate(left))
        j = sum(word[k] << j for j, k in enumerate(right))
        rows[i] |= value << j
    return rank_mod_two(rows)


def optimum(cost):
    """Minimize maximum cut cost by trying every root split of every subset."""
    best = {}
    for mask in range(1, len(cost)):
        if mask.bit_count() == 1:
            best[mask] = cost[mask]
            continue
        child = (mask - 1) & mask
        best[mask] = max(cost)
        while child:
            best[mask] = min(best[mask], max(cost[mask], best[child], best[mask ^ child]))
            child = (child - 1) & mask
    return best[len(cost)-1]


def check(n):
    r = 2*n
    m = r + 2
    sites = tuple(range(r))
    q = 2*(m-1).bit_length() + 4
    offsets = [(i+3)*q - 2 for i in sites]
    start = (0,)*m
    middle = (0, 1) + (0,)*r
    worst = [0] * (1 << r)
    count = 0
    for pairs in pairings(sites):
        base = matched(pairs, (0,)*r)
        table = {}
        for x in words(r):
            data = matched(pairs, x)
            assert_slots(base, data, offsets, x)
            edges, other = replay(m, data)
            red = (1, 0) + x
            ok = all(x[i] == x[j] for i, j in pairs)
            assert edges == {(start, middle)} | ({(middle, red)} if ok else set())
            assert other == ({red} if ok else {middle})
            table[x] = next(iter(other))[0]
        costs = []
        for mask in range(1 << r):
            k = sum((mask >> i ^ mask >> j) & 1 for i, j in pairs)
            dim = rank(table, mask, sites)
            assert dim == 1 << k
            costs.append(dim)
            worst[mask] = max(worst[mask], dim)
        assert optimum(costs) == 2
        count += 1
    for mask, dim in enumerate(worst):
        assert dim == 1 << min(mask.bit_count(), r-mask.bit_count())
    assert optimum(worst) == 1 << ((r+2)//3)
    print(f"m={m} pairings={count} descriptions={count << r} "
          f"cuts={count << r} paired=2 common={optimum(worst)}")


if __name__ == "__main__":
    for size in range(1, 4):
        check(size)
