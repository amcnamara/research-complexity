"""Exact first-stage controls for exposure.md, with two pairs of data bits."""
from itertools import product

from masks import bits, blocks, dot, rank

d, m = 4, 2
bank = ((0, 1), (2, 3))
pairs = list(product(*bank))
matrix = blocks(2, m)
rows = list(product(bits(d), range(m)))
M = 1024


def sub(a, b):
    return tuple(a[i] for i in b)


def delta(a, v):
    return sum(x != y for x, y in zip(a, v))


def quad(a, i, j, c, e):
    direct = (a[i] != c) + (a[j] != e) + (a[i]-c)*(a[j]-e)
    out = (a[i]*a[j] + (1-2*c-e)*a[i] + (1-2*e-c)*a[j] + c+e+c*e)
    assert direct == out and (out == 0) == ((a[i], a[j]) == (c, e))
    return out


def left(a, p):
    h = [int(p == j) for j in range(m)]
    for b in bank:
        for v in bits(2):
            labels, B, _ = matrix[v]
            w = sub(a, b)
            h.extend(B[labels.index((w, p))] if w != v else [0]*len(labels))
    return h + [quad(a, i, j, c, e) for i, j in pairs for c, e in bits(2)]


def anchor(U, V):
    y = [0]*m
    for b in bank:
        for v in bits(2):
            labels, _, inv = matrix[v]
            weights = [M*delta(a, v) if v == sub(V, b) else 0 for a, p in labels]
            y.extend(dot(r, weights) for r in inv)
    y.extend(int((V[i], V[j]) == tag) for i, j in pairs for tag in bits(2))
    inactive = [k for k in range(len(y)) if all(
        U[w][k] == 0 for w, (a, _) in enumerate(rows) if a == V)]
    assert all((t > 0 and k in inactive) or (t == 0 and k not in inactive)
               for k, t in enumerate(y))
    assert rank([[r[k] for k in inactive] for r in U]) == len(inactive)
    whole = rank(U)
    assert whole == len(inactive)+m
    for w, (a, p) in enumerate(rows):
        reserve = M*delta(a, V)
        assert reserve + dot(U[w], y) == 2*reserve + sum(
            quad(a, i, j, V[i], V[j]) for i, j in pairs)
    return y


def local(U):
    # Use uniform singleton marginals with opposite bits in each cross pair.
    ok = [1, 2]
    for (i, j) in pairs:
        assert quad((0, 0, 0, 0), i, j, 0, 1) > 0
    loc = [k for k in range(m, len(U[0])-4*len(pairs))]
    tail = len(U[0])-4*len(pairs)
    loc += [tail+4*i+t for i in range(len(pairs)) for t in ok]
    assert rank([[row[i] for i in loc] for row in U]) == rank(U)
    return len(loc)


def reading(a, p, x, y, u):
    z = dot(a, x)-u
    return z*(z+1)//2 - z*y[p]


def word(V, x, y, u):
    base = [reading(V, p, x, y, u) for p in range(m)]
    assert min(base) >= 0

    def cross(a):
        return sum(quad(a, i, j, V[i], V[j])*x[i]*x[j] for i, j in pairs)

    def residual(a, p):
        return M*delta(a, V) + reading(a, p, x, y, u)-base[p]-cross(a)

    vals = []
    for block in bank:
        v = sub(V, block)
        labels, B, inv = matrix[v]
        weights = []
        for b, p in labels:
            a = list(V)
            for i, q in zip(block, b):
                a[i] = q
            weights.append(residual(a, p))
        z = [dot(row, weights) for row in inv]
        assert min(z) > 0
        assert all(dot(B[i], z) == w for i, w in enumerate(weights))
        vals.append(dict(zip(labels, weights)))
    for a, p in rows:
        test = base[p] + cross(a) + sum(
            r.get((sub(a, block), p), 0) for r, block in zip(vals, bank))
        assert test == M*delta(a, V)+reading(a, p, x, y, u)
    return len(rows)


if __name__ == "__main__":
    U = [left(a, p) for a, p in rows]
    print(len(rows), "prices,", len(U[0]), "positions, rank", rank(U))
    Y = [anchor(U, v) for v in bits(d)]
    print(len(Y), "inactive bases,", local(U), "positive slots at fractional margins")
    print(sum(word(v, x, y, u)
              for v, x, y, u in product(bits(d), bits(d), bits(m), range(8))),
          "true word readings")
