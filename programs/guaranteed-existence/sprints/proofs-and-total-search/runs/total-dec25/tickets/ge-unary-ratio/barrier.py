"""Controls for the local width obstruction and grouped correction."""
from fractions import Fraction as Q
from itertools import product

from shares import BITS


def restriction(m):
    # For each position the allowed values of ONE extra bit at each (p,q)
    # are {0}, {1}, or both. Include arbitrary nondeterminism.
    tables = list(product(((0,), (1,), BITS), repeat=4))
    checked = top = 0
    for p in product(BITS, repeat=m):
        top += (-1)**(m-sum(p)) * (sum(p) % 2)
        for h in range(m):
            for table in tables:
                possible = [set(table[2*x]) | set(table[2*x+1]) for x in BITS]
                common = possible[0] & possible[1]
                if common:
                    fixed = min(common)
                else:
                    assert len(possible[0]) == len(possible[1]) == 1
                    fixed = next(iter(possible[p[h]]))
                q = [0]*m
                q[h] = next(b for b in BITS if fixed in table[2*p[h]+b])
                q[(h+1) % m] = q[h]
                assert sum(q) % 2 == 0 and fixed in table[2*p[h]+q[h]]
                checked += 1
    assert top == (-2)**(m-1)
    print("m", m, "top coefficient", top, "completions", checked)


def grouped(t):
    # Work in the independent formal coordinates 1, Y_0,...,Y_(3t-1).
    rows = [row for k in range(t) for row in (
        (f"a{k}", f"c{k}"), (f"b{k}", f"c{k}"), (f"a{k}", f"b{k}", f"a{k+1}"))]
    n = 1+len(rows)
    g = {"K": {i: -1 if i else 1 for i in range(n)}}
    for i, row in enumerate(rows, 1):
        for name in row:
            g.setdefault(name, {})[i] = 1

    def weights(seed):
        w = {"K": 1, "a0": seed}
        for k in range(t):
            a = w[f"a{k}"]
            w.update({f"b{k}": a, f"c{k}": 1-a, f"a{k+1}": 1-2*a})
        assert all(sum(w[j]*g[j].get(i, 0) for j in g) == int(i == 0) for i in range(n))
        return w

    w, r = weights(2), weights(Q(1, 3))
    left = {i: [w[i]] + [0]*(n-1) for i in g}
    right = {i: [0]*n for i in g}
    for i, j in product(g, repeat=2):
        a = round(w[i]*r[j])
        for h, c in g[j].items():
            left[i][h] -= a*c
        for h, c in g[i].items():
            right[j][h] += a*c
    assert all(abs(c) <= 1 for i in g for c in left[i] + right[i])
    # Check the stronger ordered tensor identity before commuting coordinates.
    result = [[0]*n for _ in range(n)]
    for i in g:
        for h, c in g[i].items():
            for k in range(n):
                result[h][k] += c*left[i][k]
                result[k][h] += right[i][k]*c
    assert all(result[h][k] == int(h == k == 0) for h in range(n) for k in range(n))
    print("t", t, "grouped correction passed, largest integer input bits",
          max(abs(v).bit_length() for v in w.values()))


if __name__ == "__main__":
    for length in range(2, 9):
        restriction(length)
    for stages in (1, 2, 3, 8, 16, 64, 128):
        grouped(stages)
