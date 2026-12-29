"""Compare two-record tile access with independent expansion of every walk."""
from collections import Counter, defaultdict
from itertools import permutations, product
from tiles import kind, step, zero


def local(n, x, y, read):
    """Y columns 0,...,2n-2. Column -1 at positive height is in X."""
    s = [0]*4
    if x >= 0:
        if x == 0 or x % 2:
            i = (x+1)//2
            live = read("f", i) != 0
            if y == 0:
                s[3 if x == 0 else 1] = 1
            if live:
                s[0] = int(0 < y <= i+1)
                s[2] = -int(y < i+1)
        else:
            i = read("p", x//2)
            if y == 0:
                s[3] = -1
            if i != n:
                s[0] = -int(0 < y <= i+1)
                s[2] = int(y < i+1)
    if y > 0:
        i = y-1
        k = read("f", i)
        if k:
            a = max(0, 2*i-1)
            b = -1 if k == n else 2*k
            lo, hi = sorted((a, b))
            z = 1 if a < b else -1
            if lo < x <= hi:
                s[3] = z
            if lo <= x < hi:
                s[1] = -z
    return tuple(s)


def expanded(f):
    n = len(f)
    states = defaultdict(lambda: [0]*4)

    def segment(a, b, h):
        x, y = a
        d, e = b
        while (x, y) != b:
            r = (d > x)-(d < x) if y == h else 0
            t = (h > y)-(h < y) if x != d else (e > y)-(e < y)
            u = step.index((r, t))
            assert states[x, y][u] == states[x+r, y+t][(u+2) % 4] == 0
            states[x, y][u] = -1
            x, y = x+r, y+t
            states[x, y][(u+2) % 4] = 1

    states[0, 0][3] = 1
    for i, k in enumerate(f):
        if i:
            segment((2*i, 0), (2*i-1, 0), 0)
        if k:
            segment((max(0, 2*i-1), 0), (-1, i+1) if k == n else (2*k, 0), i+1)
    return states


def check(f, report):
    n = len(f)
    inv = [n] + [f.index(k) if k in f else n for k in range(1, n)]
    routes = expanded(f)
    counts = Counter()
    for x, y in product(range(-1, 2*n-1), range(n+1)):
        reads = []

        def read(t, i):
            reads.append((t, i))
            return {"f": f, "p": inv}[t][i]

        s = local(n, x, y, read)
        assert len(reads) <= 2
        assert s == tuple(routes[x, y])
        if kind(s) == "ends":
            assert s.count(0) == 3
            counts[x < 0, sum(s)] += 1
        if x < 0:
            assert s == zero or s == (0, 1, 0, 0)
        report[kind(s)] += 1
    assert counts == Counter({(True, 1): int(n in f), (False, 1): f.count(0),
                              (False, -1): sum(k not in f for k in range(1, n))})
    return 1


def audit():
    report = Counter()
    total = 0
    for n in range(2, 6):
        for f in permutations(range(n)):
            total += check(f, report)
            total += check(tuple(k or n for k in f), report)
            for k in range(1, n):
                g = tuple(k if z == 0 else 0 if z == k else z for z in f)
                d = tuple(0 if z == k else z for z in f)
                assert d == tuple(0 if z == k else z for z in g)
                total += check(d, report)
    print(total, "placement tests including repeated deletions", dict(report))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    audit()
