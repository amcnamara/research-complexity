"""Highest Boolean Fourier slice and the elementary positive realization."""
from itertools import combinations, product
from math import factorial, prod


def leg(label, edge):
    return (-1)**((label & (edge | 4)).bit_count())


def source():
    # A four-leaf complete block on the complete bipartite graph.
    # All active tables are multiplied by 64 here. A leaf chooses label 0 or 4.
    def message(x, y, left_side):
        out = []
        for i in range(8):
            linear = sum(leg(i, e)*leg([x, y][e//2 if left_side else e % 2], e)
                         for e in range(4))
            out.append(65*4+linear)
        return out

    def root(i, j):
        return 65*4+sum(leg(i, e)*leg(j, e) for e in range(4))

    for w in product((0, 4), repeat=4):
        u, v = message(*w[:2], True), message(*w[2:], False)
        assert min(u+v) > 0
        score = sum(leg(w[e//2], e)*leg(w[2+e % 2], e) for e in range(4))
        raw = sum(root(i, j)*u[i]*v[j] for i, j in product(range(8), repeat=2))
        assert raw == 8**2*((65*4)**3+score)
    print("positive block words", 16)


def transform(a):
    b = a.copy()
    s = 1
    while s < len(a):
        for start in range(0, len(a), 2*s):
            for i in range(start, start+s):
                b[i], b[i+s] = b[i]+b[i+s], b[i]-b[i+s]
        s *= 2
    return b


def test(size, d):
    # Unnormalized Fourier matrix. Unequal weights and lower degree terms remain.
    m = list(range(1, size+1))
    vals = []
    for word in range(1 << (2*size)):
        x = [(-1)**((word >> j) & 1) for j in range(size)]
        y = [(-1)**((word >> (j+size)) & 1) for j in range(size)]
        s = 11+sum((j+1)*x[j]*y[j]+(j-1)*x[j]-2*y[j] for j in range(size))
        vals.append(prod(2*s+h for h in range(1, d+1)))
    f = transform(vals)
    rows = {sum(1 << j for j in t): prod(m[j] for j in t)
            for t in combinations(range(size), d)}
    for q, r in product(rows, repeat=2):
        value = (2**d)*factorial(d)*rows[q]*len(vals) if q == r else 0
        assert f[q+(r << size)] == value
    print("degree", d, "rank of square slice", len(rows))


if __name__ == "__main__":
    source()
    for degree in (1, 2, 3, 4):
        test(6, degree)
