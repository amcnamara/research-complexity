"""Finite tests of the decision trees on the XOR-lifted interval pyramid.

A yielded question is a function of a fresh input accessor. Only a single
reply bit is returned to the suspended protocol. The protocol returns the
one final decoder, whose input accessor is separate again.
"""
from itertools import product
from random import Random


def parity(pair):
    return pair[0] ^ pair[1]


def children(u, i):
    return ((u-1, i), (u-1, i+1)) if u > 1 else ()


def get(read, v):
    return read(v, 0), read(v, 1)


def read_pair(v):
    a = yield lambda read: read(v, 0)
    b = yield lambda read: read(v, 1)
    return a, b


def has_false(u, left, right):
    return lambda read: any(not parity(get(read, (u, i))) for i in range(left, right+1))


def walk(read, u, left, right, floor):
    """On the true transcript row floor is true throughout this cone."""
    for i in range(left, right+1):
        pair = get(read, (u, i))
        if not parity(pair):
            break
    else:
        return None
    while u > floor:
        below = tuple(get(read, v) for v in children(u, i))
        for j, p in enumerate(below):
            if not parity(p):
                u, i, pair = u-1, i+j, p
                break
        else:
            return "rule", (u, i), (pair,)+below
    return None


def parameters(n, d, g):
    assert 0 <= g <= d and n >= 1 and d >= 1
    if d == 1:
        return 1, 1, 4*n
    a = min(n, d//2)
    b = min(a, max(1, g//6))
    def rounds(x, y):
        return ((x-1)//y).bit_length()
    return a, b, 8 + 3*rounds(n, b) + 2*((n+a-1)//a) + rounds(a, b)


def protocol(n, d, g):
    a, b, _ = parameters(n, d, g)
    apex = (n, 1)
    if d == 1:
        u, i = apex
        pair = yield from read_pair(apex)
        if parity(pair):
            return lambda _: ("top", apex, (pair,))
        while True:
            below = []
            for v in children(u, i):
                below.append((yield from read_pair(v)))
            for j, p in enumerate(below):
                if not parity(p):
                    u, i, pair = u-1, i+j, p
                    break
            else:
                return lambda _: ("rule", (u, i), (pair,)+tuple(below))

    if (yield lambda read: parity(get(read, apex))):
        if g >= 6:
            return lambda read: ("top", apex, (get(read, apex),))
        pair = yield from read_pair(apex)
        return lambda _: ("top", apex, (pair,))
    u, floor = n, 0
    left, right = 1, 1
    while u-floor > b:
        mid = (floor+u)//2
        end = right+u-mid
        for i in range(left, end+1, a):
            j = min(i+a-1, end)
            if (yield has_false(mid, i, j)):
                u, left, right = mid, i, j
                break
        else:
            floor = mid
    while right-left+1 > b:
        j = (left+right)//2
        if (yield has_false(u, left, j)):
            right = j
        else:
            left = j+1
    if g >= 6:
        return lambda read: walk(read, u, left, right, floor)
    assert right == left and u == floor+1
    v = (u, left)
    values = []
    for site in (v,)+children(*v):
        values.append((yield from read_pair(site)))
    return lambda _: ("rule", v, tuple(values))


def evaluate(tree, cap, x):
    calls = 0

    def read(v, bit):
        nonlocal calls
        calls += 1
        assert calls <= cap and bit in (0, 1)
        return x[v][bit]
    return tree(read)


def run(n, d, g, x):
    prog = protocol(n, d, g)
    _, _, limit = parameters(n, d, g)
    asked = 0
    try:
        q = next(prog)
        while True:
            y = evaluate(q, d, x)
            assert y in (0, 1)
            asked += 1
            assert asked <= limit
            q = prog.send(y)
    except StopIteration as stop:
        kind, site, values = evaluate(stop.value, g, x)
    # Check the actual forbidden pair pattern, including the two units.
    if kind == "top":
        assert site == (n, 1)
        assert values == (x[site],) and parity(x[site])
    else:
        u, i = site
        pos = ((u-1, i), (u-1, i+1)) if u != 1 else ()
        assert kind == "rule" and not parity(x[site])
        assert all(parity(x[v]) for v in pos)
        assert values == (x[site],) + tuple(x[v] for v in pos)
    return asked


def inputs(n, raw=False):
    rng = Random(875+n)
    sites = [(u, i) for u in range(1, n+1) for i in range(1, n-u+2)]
    for entries in product(range(2 if raw else 4), repeat=len(sites)):
        if raw:
            pairs = [(r, r ^ v) for v in entries for r in [rng.randrange(2)]]
        else:
            pairs = [divmod(v, 2) for v in entries]
        yield dict(zip(sites, pairs))


def big(n):
    rng = Random(841+n)
    for j in range(10):
        x = {}
        for u in range(1, n+1):
            for i in range(1, n-u+2):
                # All false, all true except top, two thin paths,
                # height thresholds, then noisy false-apex instances.
                if j < 4:
                    v = [False, u != n, i != 1, i != n-u+1][j]
                elif j < 7:
                    v = u <= (j-3)*n//4
                else:
                    v = u < n and rng.randrange(2)
                r = rng.randrange(2)
                x[u, i] = r, r ^ v
        yield x


if __name__ == "__main__":
    for n in (1, 2, 3, 4, 7, 16, 31, 65, 128, 257):
        cases = inputs(n, n == 4) if n <= 4 else big(n)
        costs = {(d, g) for d in (1, 2, 3, 4, 6, 7, 13, 18, 2*n, 6*n)
                 for g in (0, min(d, 6), d)}
        count = high = 0
        for x in cases:
            for d, g in costs:
                high = max(high, run(n, d, g, x))
                count += 1
        print("height", n, "tests", count, "max questions", high)
