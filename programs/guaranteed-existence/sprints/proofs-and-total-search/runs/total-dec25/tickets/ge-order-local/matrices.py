"""Integer expansion on rectangular matrices and contraction of every violation."""
from collections import Counter
from itertools import combinations


def check(a, b):
    masks = Counter()
    n = 1 << (a*b)
    rows = range(a)
    cols = range(b)

    def bit(i, j):
        return 1 << (b*i+j)

    def prefix(i, j):
        return ((1 << j)-1) << (b*i)

    def emit(pos, neg, subs, sign=1):
        if pos & neg:
            return
        if not subs:
            masks[pos, neg] += sign
            return
        item, *rest = subs
        emit(pos, neg, rest, sign)
        emit(pos | item, neg, rest, -sign)

    for i in rows:
        emit(prefix(i, b), 0, [prefix(u, b) for u in range(i)])
        for j in cols:
            y = prefix(i, j)
            z = bit(i, j)
            factors = {u: prefix(u, j+int(u > i)) for u in rows if u != i}
            emit(y, z | sum(bit(u, j) for u in rows), list(factors.values()))
            for v in rows:
                if i == v:
                    continue
                first = sum(bit(u, j) for u in range(v))
                for l in range(j):
                    emit(y | bit(v, j) | prefix(v, l), z | first | bit(v, l),
                         [factors[u] for u in factors if u != v])

    violations = [(prefix(i, b), 0) for i in rows]
    violations += [(0, sum(bit(i, j) for i in rows)) for j in cols]
    for i, u in combinations(rows, 2):
        for j, l in combinations(cols, 2):
            d, e = bit(i, j) | bit(u, l), bit(u, j) | bit(i, l)
            violations.extend(((d, e), (e, d)))
    table = [0]*n
    for (y, z), c in masks.items():
        if not c:
            continue
        assert any(y & h == h and z & r == r for h, r in violations)
        free = n-1-y-z
        sub = free
        while True:
            table[y | sub] += c
            if sub == 0:
                break
            sub = (sub-1) & free
    assert min(table) == max(table) == 1
    print("rows, columns, inputs, support, mass", a, b, n,
          sum(bool(x) for x in masks.values()), sum(map(abs, masks.values())))


def projection(n):
    # With the diagonal fixed to one, a required 1 at i,j off the
    # diagonal is i -> j, and a required 0 is j -> i.
    groups = Counter()
    for i, k in combinations(range(n), 2):
        for x, y in combinations(range(n), 2):
            for j, l in ((x, y), (y, x)):
                arcs = [(i, j), (j, k), (k, l), (l, i)]
                if j == k or l == i:
                    groups["contradiction"] += 1
                    continue
                image = [(u, v) for u, v in arcs if u != v]
                if any((v, u) in image for u, v in image):
                    groups["contradiction"] += 1
                    continue
                assert len(image) in (3, 4)
                assert all(edge[1] == image[(p+1) % len(image)][0]
                           for p, edge in enumerate(image))
                groups[len(image)] += 1
    assert all(groups[i] for i in (3, 4, "contradiction"))
    print("rectangle images", n, dict(groups))


if __name__ == "__main__":
    for r in range(1, 5):
        for s in range(1, 5):
            check(r, s)
    projection(10)
