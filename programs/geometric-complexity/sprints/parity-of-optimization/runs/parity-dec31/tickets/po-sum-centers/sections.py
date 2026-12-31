"""Exact integral linear maps on the assigned scale. Structural tests only."""
from itertools import combinations, product
from replay import rank

D = 66
B = 4
T = D // B
K = B - 1
assert B**3 <= D < (B + 1)**3 and D % 2 == 0


def fields(n):
    return [()] + [(i,) for i in range(n)] + list(combinations(range(n), 2))


SMALL = fields(K)
LARGE = fields(D)
INDEX = {c: j for j, c in enumerate(LARGE)}
THETAS = fields(T)  # positions of the at most two positive free signs


def H(x):
    return (1,) + tuple(-u for u in x) + tuple(-u*v for u, v in combinations(x, 2))


def bit(i, y, theta):
    if i >= T*B:
        return 0
    q, j = divmod(i, B)
    leading = int(q in theta)
    return leading if j == 0 else int(leading == y[j-1])


def section(theta):
    """Sparse rows of A, computed by interpolation at H(0), H(e_i), H(e_i+e_j)."""
    values = {}
    for support in SMALL:
        y = tuple(int(i in support) for i in range(K))
        values[support] = H([bit(i, y, theta) for i in range(D)])
    for j in range(len(LARGE)):
        a = values[()][j]
        row = [a] + [a - values[i,][j] for i in range(K)]
        for i, k in combinations(range(K), 2):
            row.append(a - row[1+i] - row[1+k] - values[i, k][j])
        yield tuple((i, c) for i, c in enumerate(row) if c)


def contraction():
    """Rows of B. Negative singles and pairs are coordinates in H."""
    yield ((0, T),)
    for small in SMALL[1:]:
        row = [(0, -T)]
        for q in range(T):
            i = B*q
            positions = [i] + [i+1+j for j in small]
            row.extend((INDEX[a,], -1) for a in positions)
            row.extend((INDEX[e], 2 if len(small) == 1 else 1)
                       for e in combinations(positions, 2))
        yield tuple(row)


def apply(rows, x):
    return tuple(sum(c*x[i] for i, c in r) for r in rows)


def transpose(rows, x, n):
    z = [0]*n
    for row, a in zip(rows, x):
        for j, c in row:
            z[j] += a*c
    return tuple(z)


def main():
    e = list(contraction())
    axes = [tuple(int(i == j) for j in range(len(SMALL))) for i in range(len(SMALL))]
    signs = list(product((0, 1), repeat=K))
    assert rank([H(u) for u in signs]) == len(SMALL)
    assert all(j < len(LARGE) and all(i < T*B for i in LARGE[j])
               for row in e for j, _ in row)
    # Every one-block agreement monomial, including leading bit zero.
    for x in product((0, 1), repeat=B):
        u = tuple(int(x[0] == v) for v in x[1:])
        assert apply(e, H(x*T + (1, 1))) == tuple(T*v for v in H(u))
    # The private minor of the signed columns uses only leading positions.
    leading = [INDEX[tuple(B*q for q in c)] for c in THETAS]
    minor = []
    for theta in THETAS:
        a = list(section(theta))
        assert max(len(row) for row in a) <= 4
        for axis in axes:
            assert apply(e, apply(a, axis)) == tuple(T*z for z in axis)
            # Copied prices with a negative spare penalty give the same section.
            w = list(transpose(e, axis, len(LARGE)))
            for spare in range(T*B, D):
                w[INDEX[spare,]] -= 17
            assert transpose(a, w, len(SMALL)) == tuple(T*z for z in axis)
        for u in signs:
            column = apply(a, H(u))
            assert column == H([bit(i, u, theta) for i in range(D)])
            test = tuple(column[j] for j in leading)
            if u == signs[0]:
                minor.append(test)
            assert test == minor[-1]
    assert rank(minor) == len(THETAS) == 137
    print("d=66 b=4 t=16 k=3 spares=2, columns 2212 by 7")
    print("16 block patterns, 137 sections x 7 axes, transposes with spares")
    print("8 signs x 137 prescribed lines, common private minor of rank 137")


if __name__ == "__main__":
    main()
