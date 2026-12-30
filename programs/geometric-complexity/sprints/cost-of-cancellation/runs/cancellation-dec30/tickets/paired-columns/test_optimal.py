"""Exact tests of optimal cross-coupled lifts on matching face images."""
from itertools import product
from test_sections import dim, mixed, rank, subsets, words


def g(x, j):
    return sum((-1)**i * x[r] for i, r in enumerate(j)) - 1


def layout(k):
    length = 3*k - 1
    starts = [tuple(r*length+j for j in
                    (max(0,3*i-1),3*i+1,3*i+2,3*i+3,3*i+4))
              for r in range(2*k) for i in range(k-1)]
    return 2*k*length, starts


def slack(x, y):
    bits = [1 + a*v for v in x for a in (-1, 1)]
    return bits + [c for j in y for c in (y[j], y[j] - g(x, j), 6 - y[j])]


def certificates(k):
    n, starts = layout(k)
    z = {j: [1 if sum(r <= i for r in j) % 2 else -1 for i in range(n)]
         for j in starts}
    for j in starts:
        for h in starts:
            if j != h:
                assert sorted([g(z[j], h), g(z[h], j)]) == [-2, 0]
    columns = []
    for i in range(n):
        for a in (-1, 1):
            x = [a if u <= i else -a for u in range(n)]
            y = {j: 0 if z[j][i] == a else 6 for j in starts}
            columns.append(slack(x, y))
    for j in starts:
        for own in (4, 6, 0):
            x = z[j] if own else [-v for v in z[j]]
            y = {h: (0 if g(x, h) == 0 else 6) for h in starts}
            y[j] = own
            columns.append(slack(x, y))
    m = 2*n + 3*len(starts)
    assert len(columns) == m
    assert all(len(c) == m and min(c) >= 0 for c in columns)
    assert all(c[i] > 0 for i, c in enumerate(columns))
    for i, c in enumerate(columns):
        for j in range(i):
            assert not (c[j] > 0 and columns[j][i] > 0), (i, j)
    return m, m*(m-1)//2


def side(k, s, u):
    x, y, bits = [], {}, []
    _, starts = layout(k)
    for i in range(k):
        row = []
        for j in range(k):
            a = (2*u[i]-1)*(-1)**j if i < len(u) and j < s else -1
            row.append((a+1)//2)
            x.append(a)
            if j > 0:
                x.append(-1)
            x.append(1)
            if j < k-1:
                y[starts[i*(k-1)+j]] = 0 if i < len(u) and j < s-1 else 6
        bits.append(row)
    assert min(slack(x, y)) >= 0
    return x + list(y.values()), bits


def grids(k):
    directions = []
    ranks = []
    seen = set()
    for s in range(1, k+1):
        table = {u: side(k, s, u) for u in words(s)}
        data = [tuple(x) for x, _ in table.values()]
        assert seen.isdisjoint(data)
        seen.update(data)
        for x in data[1:]:
            directions.append([a-b for a, b in zip(x, data[0])])
        def joints(u, v):
            x, y = table[u][1], table[v][1]
            return [x[i][j]*y[j][i] for i, j in product(range(k), repeat=2)]
        ranks.append(mixed(words(s), words(s), joints))
        assert ranks[-1] == s*s
    assert rank(directions) == k*(k+1)//2
    return ranks


def pooled(k):
    width = (k+1)//2
    directions = []
    labels = list(product(range(width, k+1), words(width)))
    table = {(s,u): side(k, s, u) for s,u in labels}
    for s in range(width, k+1):
        ref = table[s, (0,)*width][0]
        for u in words(width):
            directions.append([a-b for a,b in zip(table[s,u][0], ref)])
    assert rank(directions) == width*(k-width+1)
    def read(a,b):
        x, y = table[a][1], table[b][1]
        return [x[i][j]*y[j][i] for i,j in product(range(k), repeat=2)]
    assert mixed(labels, labels, read) == width*width
    for s, h in product(range(width,k+1), repeat=2):
        a = [(s,u) for u in words(width)]
        b = [(h,v) for v in words(width)]
        assert mixed(a, b, read) == width*width
    checks = 0
    if k == 3:
        for a,b in product(subsets(words(width)), repeat=2):
            rows = [(width+u[0], u) for u in a]
            cols = [(width+v[1], v) for v in b]
            assert mixed(rows, cols, read) == dim(a)*dim(b)
            checks += 1
    return len(labels), width*width, checks


if __name__ == "__main__":
    for size in (2, 3, 4, 5, 8, 12):
        print("k, labels, unordered checks", size, *certificates(size))
    print("variable lengths, coupled ranks", grids(5))
    for size in (3, 5):
        print("pooled side, rank, subgrids", *pooled(size))
