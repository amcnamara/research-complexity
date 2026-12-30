"""Exact checks of (1)-(6), including shared first gates and a seven-product base."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def pos(x):
    return max(0, x)


def sat(x):
    return min(1, pos(x))


def recode(row):
    n = len(row)
    height = min(abs(2*x-1) for x in row)
    u = [min(sat(n*height-i), sat(n*(2*x-1))) for i, x in enumerate(row)]
    assert sum(0 < x < 1 for x in u) <= 1
    return u


def clip(z, h):
    return pos(z+h)-pos(z-h)-h


def read(q, v):
    # Two-bit nonnegative count, then one mixed layer of signed reads.
    ans = 0
    z = sum(q)
    for weight in (2, 1):
        f = sat(z-weight+1)
        z -= weight*f
        gate = 3*(2*f-1)
        ans += weight*(pos(v+gate)-pos(gate))
    return ans


def seven(q, c):
    (a, b), (d, e) = q
    (f, g), (h, i) = c
    u = read([a, e], f+i)
    v = read([d, e], f)
    w = read([a], g-i)
    x = read([e], h-f)
    y = read([a, b], i)
    z = read([d], f+g)-read([a], f+g)
    t = read([b], h+i)-read([e], h+i)
    return ((u+x-y+t, w+y), (v+x, u-v+w+z))


def buckets(n):
    # b = 2. Include a fully colliding bucket before the separating family.
    return [tuple(range(n))]+[tuple(i for i in range(n) if (i >> k) & 1 == v)
                              for k in range((n-1).bit_length()) for v in (0, 1)]


def controls(x, sets):
    d = [sat(32*z-1) for z in x]
    pref = [0]*len(x)
    for subset in sets:
        before = pref[:]
        for i in subset:
            other = max((x[j] for j in subset if i != j), default=0)
            c = min(sat(16*x[i]-1), 1-sat(32*other))
            pref[i] = sat(pref[i]+c)
        yield d, before, pref[:]
    assert all(t == 1 for w, t in zip(x, pref) if w > F(1, 8))


def window(z, a, b):
    return pos(z-a)-pos(z-b)-pos(-z-a)+pos(-z-b)


def repair(bit, residual, sets, ctrl):
    ans = 0
    for subset, (d, before, after) in zip(sets, ctrl):
        v = sum(residual[i] for i in subset)
        a, b = [sum(min(d[i], bit[i], t[i]) for i in subset) for t in (before, after)]
        ans += window(v, a, b)
    return ans


def check_repairs():
    grid = [F(i, 64) for i in (0, 1, 2, 3, 4, 5, 7, 8, 9, 11, 15, 16, 32)]
    sets = buckets(4)
    count = 0
    for a, b in product(grid, repeat=2):
        # In the first bucket a small peer can give a partial first step.
        x = (a, b, 0, 0)
        ctrl = list(controls(x, sets))
        for z, w in product((-1, F(-1, 3), 0, F(1, 3), 1), repeat=2):
            r = [v-clip(v, 1-sat(8*t-1)) for t, v in zip(x, [z, w, 1, -1])]
            for bit in product((0, 1), repeat=2):
                y = repair(bit+(1, 0), r, sets, ctrl)
                assert y == bit[0]*r[0]+bit[1]*r[1]
                count += 1
    print("signed threshold and collision checks", count)


def run():
    rng = Random(1027)
    count = 0
    n = 8
    sets = buckets(n//2)
    for comb in combinations(range(n//2), 2):
        for k in comb:
            assert any(set(s).intersection(comb) == {k} for s in sets)
    for trial in range(96):
        b = [[rng.randrange(2) for _ in range(n)] for _ in range(n)]
        for j in range(n):
            if (trial+j) % 3:
                # Set the partial index to a chosen column.
                a = (trial+3*j) % n
                h = (a+F(trial % 33, 64))/n
                b[j][a] = (1+h)/2
        z = [[F(rng.randrange(-16, 17), 16) for _ in range(n)] for _ in range(n)]
        if trial % 2:
            norm = sum(abs(v) for row in z for v in row)
            z = [[v/norm for v in row] for row in z]
        for start in range(0, n, 2):
            u = list(map(recode, b[start:start+2]))
            q = [[sat(3*x-1) for x in row] for row in u]
            x = [max(min(v, 1-v) for row in u for v in row[k:k+2])
                 for k in range(0, n, 2)]
            c = [[clip(v, 1-sat(8*x[a//2]-1)) for v in row] for a, row in enumerate(z)]
            ctrl = list(controls(x, sets))
            out = [[0]*n for _ in range(2)]
            for a, t in product(range(0, n, 2), repeat=2):
                y = seven([row[a:a+2] for row in q], [row[t:t+2] for row in c[a:a+2]])
                for i, k in product(range(2), repeat=2):
                    assert y[i][k] == sum(q[i][s]*c[s][t+k] for s in (a, a+1))
                    out[i][t+k] += y[i][k]
            for i, t in product(range(2), range(n)):
                for a in range(2):
                    r = [z[k][t]-c[k][t] for k in range(a, n, 2)]
                    out[i][t] += repair(q[i][a::2], r, sets, ctrl)
                if all(v in (0, 1) for v in b[start+i]):
                    assert out[i][t] == sum(v*row[t] for v, row in zip(b[start+i], z))
                    count += 1
    print("intact output entries", count)


if __name__ == "__main__":
    check_repairs()
    run()
