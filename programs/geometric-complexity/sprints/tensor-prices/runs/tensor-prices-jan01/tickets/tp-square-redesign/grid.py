"""Integer grid, real quaternion register and rational certificate on the same inputs."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod

from reserve import at_nodes, mul


def quat(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def norm(x):
    return sum(a*a for a in x)


def word_vector(x):
    return (128, 8*(1+x[0]+2*x[1]), 1+x[2]+2*x[3], 0)


def check_block():
    # U = (8u)^2/64^2 + v^2/64^2. Expand as convex combination of monomials.
    mon = []
    for c, i in [(8, 0), (1, 2)]:
        terms = [(1, set()), (1, {i}), (2, {i+1})]
        for (a, S), (b, T) in product(terms, repeat=2):
            mon.append((Q(c*c*a*b, 4096), sorted(S | T)))
    mon.append((1-sum(a for a, _ in mon), None))  # value identically zero
    assert all(a >= 0 for a, _ in mon)
    rows = {}
    for x in product((0, 1), repeat=4):
        z = word_vector(x)
        u = Q(norm(z)-128**2, 4096)
        active = [int(S is not None and all(x[i] for i in S or [])) for _, S in mon]
        assert u == sum(a*b for (a, _), b in zip(mon, active))
        comp = Q(0)
        for (a, S), (b, T) in product(mon, repeat=2):
            if S is None or T is None:
                comp += a*b
            else:
                indices = sorted(set(S+T))
                comp += a*b*sum((1-x[i])*prod(x[j] for j in indices[:h])
                                for h, i in enumerate(indices))
        assert comp == 1-u*u
        # delta=1/4, k=4, R=6. Use the actual nonnegative correction.
        c = 1-Q(5, 64)+u/4+Q(5, 64)*comp
        y = 6*(u/8)**2
        assert c == (1+u/8)**2-y and c > 0
        rows[x] = u, y, c
    assert len({u for u, _, _ in rows.values()}) == len(rows)
    # Every pair straddling a split forces a nonzero minor at zero exterior.
    for i, j in combinations(range(4), 2):
        matrix = [norm(word_vector([a*int(k == i)+b*int(k == j) for k in range(4)]))
                  for a, b in product((0, 1), repeat=2)]
        assert matrix[0]*matrix[3] != matrix[1]*matrix[2]
    return rows


def check_product(rows):
    count = 0
    for words in product(rows, repeat=4):
        v = (1, 0, 0, 0)
        for w in words:
            v = quat(word_vector(w), v)
        assert norm(v) == prod(norm(word_vector(w)) for w in words)
        count += 1
    # Every unordered quadruple, with repetition, using the two-node
    # Gaussian formula via its polynomial. The scalar identity is symmetric.
    from itertools import combinations_with_replacement
    x = Q(6, 5)
    scalar = 0
    for data in combinations_with_replacement(rows.values(), 4):
        val = prod(y for u, y, c in data)
        for i in range(4):
            p = [x*data[i][2]]
            for j, (u, y, c) in enumerate(data):
                if i != j:
                    p = mul(p, [y, x*c])
            val += at_nodes(p, [1, -6, 6])
        assert val == x**4*prod(1+u/4 for u, y, c in data)
        scalar += 1
    return count, scalar


def changes(rows):
    # Check the two ordinary
    # features 1,U on triples of distinct words.
    data = list(rows.values())
    K = []
    for i in range(2, len(data)):
        u, v, w = data[0][0], data[1][0], data[i][0]
        coeff = [v-w, w-u, u-v]
        assert sum(coeff) == sum(a*b for a, b in zip(coeff, [u, v, w])) == 0
        K.append((coeff, [0, 1, i]))
    tested = 0
    for (c, I), (d, J) in product(K, repeat=2):
        for f in (0, 1):
            # Free value on the exceptional factor, in each of its three rows.
            for e in range(3):
                for power in (0, 1):
                    assert sum(a*b*int((i if f == 0 else j) == e) *
                               data[J[j] if f == 0 else I[i]][0]**power
                               for i, a in enumerate(c) for j, b in enumerate(d)) == 0
                    tested += 1
    return tested


if __name__ == "__main__":
    block = check_block()
    print("register words and distinct quadrature tests", check_product(block))
    print("two-kernel cancellations", changes(block))
