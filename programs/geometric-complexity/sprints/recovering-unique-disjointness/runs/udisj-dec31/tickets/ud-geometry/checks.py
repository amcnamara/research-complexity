"""Exact examples for the two selection rules. Only standard Python."""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def bits(n):
    return product((0, 1), repeat=n)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def pairs(n):
    return combinations(range(n), 2)


def point(x):
    return tuple(x) + tuple(a * b for a, b in combinations(x, 2))


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivots:
                pivots[i] = [z / v[i] for z in v]
                break
            v = [z - v[i] * w for z, w in zip(v, pivots[i], strict=True)]
    return len(pivots)


def row(a, n):
    b = a + (0,) * (n - len(a))
    return b + tuple(-2 * b[i] * b[j] for i, j in pairs(n))


def signed_optimizer(w):
    assert min(map(abs, w)) > 0 and len(set(map(abs, w))) == len(w)
    q = [0] * len(w)
    for j, i in enumerate(sorted(range(len(w)), key=lambda i: abs(w[i]))):
        q[i] = (1 if w[i] > 0 else -1) * (4*j + 3)
    return tuple(q)


def count_prices(k):
    # Coefficients of (a.x)((c - H a).x), reduced on bits.
    a = (1,) * k + tuple(-(1 << j) for j in range(k.bit_length()))
    n = len(a)
    base = 4 * max(map(abs, a)) + 3
    c = tuple(base**j for j in range(n))
    H = base**(n+2)
    assert H > sum(c)
    b = tuple(c[i] - H * a[i] for i in range(n))
    u = tuple(a[i] * b[i] for i in range(n)) + tuple(
        a[i] * b[j] + a[j] * b[i] for i, j in pairs(n))
    q = signed_optimizer(u)
    words = []
    projected = []
    for x in bits(n):
        value = dot(u, point(x))
        assert value == dot(a, x) * dot(b, x)
        if value == 0:
            projected.append(x[:k])
        else:
            assert value < 0
        words.append((x, value, point(x)))
    assert sorted(projected) == list(bits(k))
    total = 0
    for a0 in bits(k):
        if not any(a0):
            continue
        w = tuple(5 * e + f for e, f in zip(u, row(a0, n), strict=True))
        assert signed_optimizer(w) == q
        scores = []
        for x, value, p in words:
            score = dot(w, p)
            scores.append(score)
            assert 1 - score == (1-dot(a0, x[:k]))**2 - 5 * value
            total += 1
        assert max(scores) == 1
    return total


def fiber():
    # First four bits have weight two. Two other banks encode the root
    # and the first three spins, the second bank with all signs reversed.
    # E has basis the first bank. Test two quotients on cross pairs.
    winners = []
    for x in bits(12):
        desired = (0,) + x[:3]
        score = -(sum(x[:4])-2)**2
        score -= sum((x[i+4]-desired[i])**2 + (x[i+8]+desired[i]-1)**2
                     for i in range(4))
        assert score <= 0
        if score == 0:
            winners.append(x)
    assert len(winners) == 6 and {x[:2] for x in winners} == set(bits(2))
    for a in [(1, 0), (0, 1), (1, 1)]:
        assert max(dot(row(a, 12), point(x)) for x in winners) == 1
    # S is symmetric 4 by 4. The rows for (i,j) read -S_ij.
    slots = [(i, j) for i in range(4) for j in range(i+1)]

    def entry(i, j):
        z = (max(i, j), min(i, j))
        return [int(key == z) for key in slots]

    direct = [entry(i, j) for i in range(4) for j in range(4)]
    assert rank(direct) == 10
    # A nontrivial earlier offset uses a pair from within the first bank.
    mixed = []
    for i in range(4):
        for j in range(4):
            mixed.append([2*x - y + z for x, y, z in zip(
                entry(i, j), entry(i, j-1) if j else [0]*10,
                entry(i, (i+1) % 4), strict=True)])
    assert rank(mixed) == 10
    return len(winners)


def grid():
    # Three fixed 3-dimensional spaces on two retained bits with three
    # integer readings. K_B consists of [I;B] S [I;B]^t for symmetric S.
    # Such spaces lift to the actual bits by using the units digits only.
    spaces = (((1, 0), (0, 1), (1, 1)),
              ((1, 2), (0, 0), (2, 1)),
              ((2, 2), (1, 1), (0, 2)))
    good = 0
    for a in product(tuple(product(range(3), repeat=2)), repeat=3):
        flags = []
        for b in spaces:
            diff = [(u-w, v-z) for (u, v), (w, z) in zip(a, b, strict=True)]
            # Equation (3), using the first two rows of its output.
            equations = [r for u, v in diff for r in [(u, v, 0), (0, u, v)]]
            success = rank(equations) == 3
            assert success == any(u*z != v*w for (u, v), (w, z)
                                  in combinations(diff, 2))
            flags.append(success)
        good += all(flags)
    assert 0 < good < 3**6
    # The last weight matters. With a zero here, the second space survives.
    bad = ((0, 1), (2, 2), (1, 0))
    assert rank([(u-w, v-z) for (u, v), (w, z)
                 in zip(bad, spaces[1], strict=True)]) == 1
    a = ((0, 1), (2, 2), (1, 1))
    assert all(rank([(u-w, v-z) for (u, v), (w, z) in zip(a, b, strict=True)]) == 2
               for b in spaces)
    projected = []
    for x in bits(11):
        y = [dot((1, 2, 4), x[2+3*j:5+3*j]) for j in range(3)]
        value = -sum((dot(a[j], x[:2])-y[j])**2 for j in range(3))
        if value == 0:
            projected.append(x[:2])
        else:
            assert value < 0
    assert sorted(projected) == list(bits(2))
    return good


def simple_controls(k):
    # Moving cube and pinned repair. Box supports are coordinatewise.
    n = k+1
    for a in bits(k):
        if not any(a):
            continue
        w = row(a, n)
        assert all(((n+1)*w[i]-sum(w[:n]) > 0) == bool(w[i]) for i in range(n))
        corner = (1,)*n + (0,)*comb(n, 2)
        assert dot(w, corner) == sum(max(z, 0) for z in w)
        prices = (0,)*n + tuple(a[i] if j == k else -2*a[i]*a[j] for i,j in pairs(n))
        assert all((n+1)*prices[i]-sum(prices[:n]) == 0 for i in range(n))
        assert max(dot(prices, point(x)) for x in bits(n)) == 1
        for x in bits(n):
            j = dot(a, x[:k])
            assert dot(prices, point(x)) == j*x[k]-j*(j-1)


def storage():
    # Four primary bits, followed by two digits z and three digits y.
    # The first reading uses z's low bit. Primary blocks {0,1}, {2,3}.
    # The third space adds the reading of x_0 on y's low bit.
    n = 9
    e = [tuple(int(i == j) for i in range(n)) for j in range(n)]
    spaces = [(e[0], e[1]), (e[2], e[3]),
              (tuple(x + y for x, y in zip(e[0], e[6], strict=True)), e[1])]
    second = (0, 1, 0, 1, -1, -2, 0, 0, 0)
    for alpha in range(3):
        first = (alpha, 0, 1, 0, 1, 0, -1, -2, -4)
        dimensions = []
        for a, b in spaces:
            # Columns of the matrix basis are aa', ab'+ba', bb'.
            def xyz(i, j):
                return a[i]*a[j], a[i]*b[j] + b[i]*a[j], b[i]*b[j]

            def equations(row, size):
                return [[dot(row, [xyz(i, j)[l] for j in range(n)])
                         for l in range(3)] for i in range(size)]

            constraints = equations(first, n)
            remaining = [xyz(i, j) for i in range(6) for j in range(i+1)]
            initial = rank(constraints + remaining) - rank(constraints)
            constraints += equations(second, 6)
            primary = [xyz(i, j) for i in range(4) for j in range(i+1)]
            final = rank(constraints + primary) - rank(constraints)
            dimensions.append((initial, final))
        miss = (3, 1)
        hit = (1, 0)
        assert dimensions == [[miss, hit, hit], [hit, hit, miss], [hit]*3][alpha]

        words = [(x, -dot(first, x)**2-dot(second, x)**2) for x in bits(n)]
        winners = [x for x, score in words if score == 0]
        assert sorted(x[:4] for x in winners) == list(bits(4))
        for a0 in bits(4):
            if not any(a0):
                continue
            w = row(a0, n)
            assert max(score + dot(w, point(x)) for x, score in words) == 1
            for x in winners:
                assert 1-dot(w, point(x)) == (1-dot(a0, x[:4]))**2

    # Three disjoint blocks with the same two standard basis columns
    # attain the subset-sum lower bound (M + 1)^s = 16.
    assert len({(sum(x[::2]), sum(x[1::2])) for x in bits(6)}) == 16
    return 3 * 15 * 2**n


if __name__ == "__main__":
    simple_controls(5)
    print("sequential storage row/word checks", storage())
    print("fiber winners", fiber())
    print("grid arrays succeeding simultaneously out of 729", grid())
    print("whole-body row/word checks", sum(count_prices(k) for k in range(2, 8)))
