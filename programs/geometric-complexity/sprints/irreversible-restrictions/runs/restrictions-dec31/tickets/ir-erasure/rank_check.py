"""Exact local checks of (29)-(34). This is a prefix, not an optimum circuit."""
from fractions import Fraction
from itertools import product


def minus(x, y, c=1):
    return tuple(a - c*b for a, b in zip(x, y))


def combine(weights, vectors, width):
    result = (0,)*width
    for w, row in zip(weights, vectors, strict=True):
        if w:
            result = minus(result, row, -w)
    return result


def unit(i, n):
    return tuple(int(k == i) for k in range(n))


def echelon(basis, v, op=()):
    """Keep the row operations as well as the image in the common space."""
    for j in range(len(v)):
        x = v[j]
        if not x:
            continue
        if j in basis:
            prev, saved = basis[j]
            v, op = minus(v, prev, x), minus(op, saved, x)
        else:
            basis[j] = (tuple(Fraction(y, x) for y in v),
                        tuple(Fraction(y, x) for y in op))
            return True, op
    return False, op


def rank(rows):
    basis = {}
    for row in rows:
        echelon(basis, row)
    return len(basis)


u, h = 6, 2
d = u*u
n = h+d
r = (d + 4*(u+1)-1)//(4*(u+1))
signs = list(product((-1, 1), repeat=u))
raw_index = range(h, n)
# Two dense predecessor columns and a signed band below the diagonal.
A = [tuple((0 if j >= i else
            (i+1 if j == 0 else (-1)**i if j == 1 else
             (-1)**(i-j) if i-j <= 3 else 0))
           for j in range(n)) for i in range(n)]


def raw(a):
    return [unit(i, u) for i in range(h)] + [
        tuple(a[i]*x for x in unit(j, u)) for i in range(u) for j in range(u)]


def actual(a):
    # All rows are homogeneous in z. Use a tiny positive multiple of this
    # integer point to enter the open l1 ball of (27).
    pos, f = [], []
    for i, row in enumerate(raw(a)):
        v = minus(row, combine(A[i][:i], pos, u), -1)
        value = sum(x*(10**40)**k for k, x in enumerate(v))
        assert value or not any(v)
        f.append(v)
        pos.append(v if value > 0 else (0,)*u)
    return f, pos


trials = [actual(a) for a in signs]
orientation = [int(2*sum(any(p[i]) for f, p in trials) >
                   sum(any(f[i]) for f, p in trials)) for i in range(n)]
assert 0 < sum(orientation) < n


def test(diagonal):
    # W=(I-AP)^(-1) A and R=(I-AP)^(-1) BT, by forward substitution.
    AP = [tuple(x*diagonal[j] for j, x in enumerate(row)) for row in A]

    def solve(rhs, width):
        out = []
        for i, row in enumerate(rhs):
            out.append(minus(row, combine(AP[i][:i], out, width), -1))
        return out

    W = solve(A, n)
    C = [row[:h] for row in W]
    frame = [solve(raw(a), u) for a in [(0,)*u] + [unit(j, u) for j in range(u)]]
    assert rank([sum((R[i] for R in frame), ()) for i in raw_index]) == d
    free = list(raw_index)
    groups = []
    while 2*len(free) >= d:
        pivots, dependent, basis = [], [], {}
        for i in free:
            new, op = echelon(basis, C[i], unit(i, n))
            if new:
                pivots.append(i)
            else:
                dependent.append((i, op))
        for R in frame:
            L, J, witness = [], pivots.copy(), {}
            for i, op in dependent:
                assert not any(combine(op, C, h))
                if echelon(witness, combine(op, R, u))[0]:
                    L.append(op)
                    J.append(i)
                    if len(L) == r:
                        break
            if len(L) == r:
                break
        assert len(L) == r and len(J) <= h+r
        assert all(all(k in J or not x for k, x in enumerate(op)) for op in L)
        free = [i for i in free if i not in J]
        groups.append((J, L, [combine(op, W, n) for op in L]))
    assert 2*len(groups)*(h+r) >= d
    sums = [0]*len(groups)
    total = local = incoming = paid = 0
    for a, (f, pos) in zip(signs, trials, strict=True):
        R = solve(raw(a), u)
        e = [minus(x, y, b) for x, y, b in zip(pos, f, diagonal, strict=True)]
        assert all(R[i] == minus(f[i], combine(W[i], e, u)) for i in range(n))
        used = 0
        for k, (J, L, T) in enumerate(groups):
            external = [v if j >= h and j not in J else (0,)*u
                        for j, v in enumerate(e)]
            m = sum(any(f[i]) for i in J)
            rho = rank([combine(op, external, u) for op in T])
            c = sum(any(x) and any(row[j] for row in T)
                    for j, x in enumerate(external))
            val = rank([combine(op, R, u) for op in L])
            assert val <= m+rho and rho <= c
            sums[k] += val
            used += m
            incoming += rho
            paid += c
        strict = sum(any(row) for row in f)
        assert used <= strict
        local += used
        total += strict
    assert all(2*x >= len(signs)*r for x in sums)
    assert sum(sums) <= local + incoming and incoming <= paid
    print("positive predictions, groups, ranks, local, outside rank, uses, strict:",
          sum(diagonal), len(groups), sum(sums), local, incoming, paid, total)


if __name__ == "__main__":
    test([0]*n)
    test(orientation)
    test([1]*n)
    losses = [sum(x == -1 for x in a) for a in signs]
    assert 2*sum(losses) == u*len(signs)
    print("sharp diagonal loss", Fraction(sum(losses), len(signs)))
