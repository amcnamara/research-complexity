"""Exact checks of the selected-request table. No asymptotic fallback at toy sizes."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, lcm
from check_forced import basis


def expand(v, anchors):
    """Coordinates in the anchor basis, by exact elimination."""
    u = len(v)
    rows = [[F(x) for x in col] + [F(b)] for col, b in zip(zip(*anchors), v)]
    for i in range(u):
        k = next(k for k in range(i, u) if rows[k][i])
        rows[i], rows[k] = rows[k], rows[i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for k in range(u):
            if k != i:
                rows[k] = [a-rows[k][i]*b for a, b in zip(rows[k], rows[i])]
    return tuple(row[-1] for row in rows)


def sample(u, n, p):
    q = u*n
    assert q < p <= 2*q <= u**4
    assert all(p % k for k in range(2, p))
    a = [tuple(pow(t, j, p) for j in range(u)) for t in range(q)]
    assert len(set(a)) == q
    full = sum(len(basis(rows)) == u for rows in combinations(a, u))
    assert full == comb(q, u)
    coords = [expand(v, a[:u]) for v in a]
    rows, terminal, used = [], [], []
    pivots = [[], []]
    for z in range(q):
        h, i = divmod(z, u)
        touched = set()
        for j in range(u):
            c = [0]*(u*q)
            if j == i:
                c[i*q:i*q+u] = coords[z]
            else:
                y = h*u+j
                c[j*q+z] = 1
                c[i*q+y] += 1
                for s in range(u):
                    c[i*q+s] -= coords[y][s]
                pivots[int(j > i)].append((j, z, c))
            touched.update(k for k, v in enumerate(c) if v)
            for b in range(u):
                out = [sum(c[b*q+t]*a[t][s] for t in range(q) if c[b*q+t])
                       for s in range(u)]
                assert out == (list(a[z]) if b == j else [0]*u)
            terminal.append(tuple(v if k % q >= u else 0 for k, v in enumerate(c)))
            rows.append(c)
        used.append(len(touched))
        assert u <= used[-1] <= 3*u-2
    for z in range(q):
        h, i = divmod(z, u)
        for j in range(u):
            assert terminal[z*u+j] == terminal[(h*u+j)*u+i]
    for selected, sign in zip(pivots, (1, -1)):
        selected.sort(key=lambda row: (sign*row[0], row[1]))
        for pos, (j, z, c) in enumerate(selected):
            assert c[j*q+z] == 1
            assert all(not other[j*q+z] for _, _, other in selected[pos+1:])
    assert sum(map(len, pivots)) == q*(u-1)
    cleared = []
    for row in rows:
        multiplier = lcm(*(x.denominator for x in row))
        cleared.append([int(x*multiplier) for x in row])
    rank = len(basis(cleared))
    assert (u-1)*q <= 2*rank <= (u-1)*q + 2*u*u
    # Multiplying a direct row by the inverse of I + the all-ones matrix
    # preserves rank. Clear common denominators before the calculation.
    size = q*u
    dense = [[(size+1)*int(j == i)-1 for j in range(size)] for i in range(size)]
    assert len(basis(dense)) == size and all(all(row) for row in dense)
    print('u, words, full minors, max cost, direct and paired ranks, unit tests',
          u, q, full, max(used), size, rank, q*u**3)


def orders():
    trials = 0
    for u in range(3, 7):
        for bits in product((0, 1), repeat=u):
            k = sum(bits)
            price = u + k*(u-1)
            total = 0
            for perm in permutations(range(u)):
                kept = next((i for i, j in enumerate(perm) if bits[j]), u)
                total += kept
                if price <= 3*u-2:
                    assert k <= 2
                    if k == 2:
                        assert price == 3*u-2 and 2*(u-2) >= u-1
                trials += 1
            assert total*(k+1) == factorial(u)*(u-k)
            assert (price-1)*((u-k)+(k+1)) == (u*u-1)*(k+1)
    print('bad sets and orders', trials)


def adverse():
    # Antipodal sign blocks fail the general-position test.
    for u in (4, 5, 6):
        word = [1]*u
        flip = lambda S: [-1 if i in S else 1 for i in range(u)]
        terms = [flip({1}), flip({2}), flip({1, 2})]
        assert [a+b-c for a, b, c in zip(*terms)] == word
        assert len(basis(terms+[word])) == 3 < u


if __name__ == '__main__':
    sample(3, 2, 7)
    sample(4, 3, 13)
    sample(5, 4, 23)
    orders()
    adverse()
