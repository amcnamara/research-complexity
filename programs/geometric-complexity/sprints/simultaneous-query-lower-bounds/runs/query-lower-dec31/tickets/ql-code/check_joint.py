"""Exact checks of supplied decoder arrays, their relations and the path examples."""
from itertools import product
from sympy import Matrix, eye, kronecker_product, ones, zeros


def details(c, b):
    """Return the ranks of C, B, C(ker B), and B(ker C), respectively."""
    def on_kernel(f, g):
        return (f * Matrix.hstack(zeros(g.cols, 0), *g.nullspace())).rank()
    rc, rb = c.rank(), b.rank()
    k, e = on_kernel(c, b), on_kernel(b, c)
    assert rc + e == rb + k == c.col_join(b).rank()
    return rc, rb, k, e


def capture():
    # Independent output directions on the same two-row grid.
    u = 2
    identity = eye(u * u)
    b = identity.row_join(kronecker_product(ones(u, 1), eye(u)))
    c = eye(6)
    # Each request has a separate pair of labels. The last pair overlaps
    # the other pairs in *measured span* alone.
    d = b
    assert d * c == b and details(c, b) == (6, 4, 2, 0)
    x = [0, 1, 2, 3]
    assert c[x, 4:6].rank() == 0
    assert d[:, x].rank() == d[:, x].row_join(b[:, 4:6]).rank()
    # Joint cancellations concentrate both output directions of a difference.
    c = Matrix.vstack(eye(4), eye(2).row_join(eye(2)))
    d = identity.row_join(zeros(4, 2))
    assert d * c == b[:, :4]
    for block in (c[:, :2], c[:, 2:]):
        assert block[4:, :].rank() == 2
    assert c[4:, :].rank() == 2
    # Arbitrary invertible mixing transports the equations but changes support.
    m = eye(6) + ones(6)
    assert (d * m.inv()) * (m * c) == b[:, :4]
    assert details(m * c, b[:, :4]) == details(c, b[:, :4]) == (4, 4, 0, 0)
    assert all((m * c)[i, 0] for i in range(6))


def signs(u):
    h = u.bit_length() - 1
    words = list(product((-1, 1), repeat=u))
    labels = [(i, p, j) for i in range(0, u, h)
              for p in product((-1, 1), repeat=min(u-i, h)) for j in range(u)]
    assert len(labels) <= u**3
    c, d = zeros(len(labels), len(words)*u), zeros(u*u, len(labels))
    for l, (i, p, j) in enumerate(labels):
        for r, entry in enumerate(p):
            d[(i+r)*u+j, l] = entry
        for w, a in enumerate(words):
            if a[i:i+len(p)] == p:
                c[l, w*u+j] = 1
    b = kronecker_product(Matrix(words).T, eye(u))
    assert d * c == b
    assert all(sum(c[:, w*u:(w+1)*u]) == u*((u+h-1)//h) for w in range(len(words)))
    rc, rb, k, err = details(c, b)
    assert rb == u*u and rc - k == rb and err == 0
    print("signs", u, "words, labels, ranks", len(words), len(labels), (rc, rb, k, err))


def path(n):
    # Four rows, u outputs. The final row is the tag row.
    u = 4
    last = u - 1
    a, b, z, tag = eye(u).columnspace()
    rows = [a, b]
    core = [tag, a] + [a+b+i*tag for i in range(1, n)] + [rows[(n-1)%2]+z]
    assert all(0 <= t < u**4 for word in core for t in word)
    assert len(set(map(tuple, core))) == len(core)
    target = kronecker_product(Matrix.hstack(*core), eye(u))
    # Labels 0..u-1 serve the tag, followed by helpers for a,b,z and the path.
    offset = u + 3*last
    c = zeros(offset+n, target.cols)
    c[:u, :u] = eye(u)
    for q, word in enumerate(core[1:], 1):
        for j in range(u):
            c[j, q*u+j] = word[-1]
            if j < last:
                for r in range(3):
                    c[u+r*last+j, q*u+j] = word[r]
            else:
                for i in (q-2, q-1):
                    if 0 <= i < n:
                        c[offset+i, q*u+j] = 1
    # The final target is the only broken direction with the left continuation.
    r = details(c, target)
    assert r[3] == 1
    mix = eye(c.rows) + ones(c.rows)
    assert details(mix*c, target) == r
    unit = eye(u)[:, last]
    def witness(cut, change=False):
        helpers = [eye(u*u)[:, (u-1)*u:]]
        helpers.extend(eye(u*u)[:, r*u:r*u+last] for r in range(3))
        for i in range(n):
            row = rows[i%2] + (0 if i < cut else (-1)**(n-1-i))*z
            if change and i == 1:
                row = a+b
            helpers.append(kronecker_product(row, unit))
        return Matrix.hstack(*helpers)
    for cut in range(1, n):
        err = witness(cut)*c - target
        assert [j for j in range(err.cols) if not err[:, j].is_zero_matrix] == [(cut+1)*u+last]
    alt = c.copy()
    alt[offset, 2*u+last] = alt[offset+2, 3*u+last] = 0
    assert witness(2, True)*alt == target
    assert details(alt, target)[3] == 0
    print("path", n, "cuts, ranks, repaired defect", n-1, r, 0)


if __name__ == "__main__":
    capture()
    for size in (2, 3, 4):
        signs(size)
    for length in (3, 4, 7, 10):
        path(length)
