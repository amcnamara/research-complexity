"""Perturb two orthogonal cut weights and replay a greedy projection flag."""

from fractions import Fraction as Q
from itertools import combinations

from build import law
from gram import extend


def replay(n):
    rows = list(law(n))
    t, r = len(rows), len(rows)-n+1
    eps = Q(1, n**5)
    c = [(n-1)*p for p, _ in rows]
    a = (n-1)*eps
    c[0] += a
    c[2] -= a
    assert min(c) > 0 and sum(c) == n-1
    columns = [sum((x == 1) << j for j, x in enumerate(y)) for _, y in rows]
    dot = [[n-2*(x ^ y).bit_count() for y in columns] for x in columns]
    assert dot[0][2] == 0
    # W changes by a*(y_0 y_0' - y_2 y_2'). On their two orthogonal
    # directions W/n has eigenvalues 1+a and 1-a, respectively.
    def entry(i, j):
        adj = a * (dot[i][0]*dot[0][j]/(1+a) - dot[i][2]*dot[2][j]/(1-a))/n
        return (n/c[i] if i == j else 0) - dot[i][j] + adj
    R = [[entry(i, j) for j in range(t)] for i in range(t)]
    h = [R[i][i] for i in range(t)]
    b = [sum(v*x for v, x in zip(c, row))/n for row in R]
    norm = sum(v*x for v, x in zip(c, b))/n
    assert sum(v*x for v, x in zip(c, h)) == n*r
    assert 1-Q(2, n) <= norm <= 1-Q(1, n)
    assert max(abs(x-1) for x in b) <= 12*n*eps
    assert all(abs(R[i][j]+dot[i][j]) <= 8*n*n*eps for i, j in combinations(range(t), 2))
    assert any(x.denominator > 1 for x in h)
    assert all(abs(x - round(x)) <= (r+1)*8*n*n*eps for x in h)
    rem = [row + [val] for row, val in zip(R, b)] + [b + [norm]]
    rounded = [[Q(round(x)) for x in row] + [Q(1)] for row in R]
    rounded.append([Q(1)]*t + [Q(0)])
    D = D0 = Q(1)
    active = 0
    for dim in range(r+1):
        delta = rem[t][t]
        assert sum(v*x for v, x in zip(c, rem[t])) == n*delta
        assert sum(v*x**2 for v, x in zip(c, rem[t])) == n*delta
        F, F0 = D*(norm-delta), -D0*rounded[t][t]
        assert F0.denominator == D0.denominator == 1
        error = max(abs(D-D0), abs(F-F0))
        if 2*error < D-F and D*(1-norm) <= Q(1, 4):
            assert F0 < D0 and D*delta >= Q(1, 4)
            lost = sum(v for v, x in zip(c, h) if x > 64*r*D)
            assert lost <= n*delta/8
            active += 1
        # The example has larger support than (22). The residual can
        # disappear before the whole complement is spanned.
        if delta == 0:
            break
        assert delta > 0 and dim < r
        i = min((j for j in range(t) if rem[t][j] >= delta/2), key=lambda j: h[j])
        assert rem[i][i] >= delta/4
        rem, factor = extend(rem, [i], [i])
        rounded, factor0 = extend(rounded, [i], [i])
        D *= factor
        D0 *= factor0
    print(f"N={n:3d}, greedy steps={dim}/{r}, steps with both separation premises={active}")


if __name__ == "__main__":
    for q in range(2, 8):
        replay(1 << q)
