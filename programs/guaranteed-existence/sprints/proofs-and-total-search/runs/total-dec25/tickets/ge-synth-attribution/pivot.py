"""Exact small-cube tests for integral functions and two-list correction."""
from fractions import Fraction as F
from itertools import product
from random import Random

empty = frozenset()


def put(p, c, w):
    if any(-x in c for x in c):
        return
    if w:
        p[c] = p.get(c, 0) + w
        if not p[c]:
            del p[c]


def norm(p):
    return sum(abs(w) for w in p.values())


def join(p, q, s=1):
    out = p.copy()
    for c, w in q.items():
        put(out, c, w*s)
    return out


def gate(p, c, s=1):
    out = {}
    for v, w in p.items():
        put(out, v | c, w*s)
    return out


def integral(p):
    # Input is assumed integer-valued. Coefficients may be fractional.
    out, r = {}, {}
    for c, w in p.items():
        put(out, c, int(w))
        put(r, c, w-int(w))
    if not r:
        return out
    active = sorted({abs(x) for c in r for x in c})
    assert active, "a nonintegral constant was reached"
    for x in active:
        u, v, w = {}, {}, {}
        for c, a in r.items():
            if x in c:
                w[c-{x}] = a
            elif -x in c:
                v[c-{-x}] = a
            else:
                u[c] = a
        if min(len(v), len(w)) < len(u):
            break
    if len(u) <= min(len(v), len(w)):
        l = gate(integral(join(u, v)), {-x})
        m = gate(integral(join(u, w)), {x})
    else:
        if len(v) > len(w):
            x, v, w = -x, w, v
        l = integral(join(u, v))
        m = gate(integral(join(w, v, -1)), {x})
    ans = join(join(out, l), m)
    assert norm(ans) <= norm(p)+len(p)**2-len(p)
    assert 2*max(map(len, ans), default=0) <= 3*max(map(len, p))
    return ans


def evaluate(p, true):
    return sum(w for c, w in p.items() if c <= true)


def assignments(n):
    for signs in product((-1, 1), repeat=n):
        yield frozenset(s*i for i, s in enumerate(signs, 1))


def correct(binary, real):
    # Compute only the small-error lists. Keep each outer source intact.
    errors = {(c, d): a*b-round(a*b) for c, a in binary.items() for d, b in real.items()}
    out = {}
    for c in binary:
        t = {d: errors[c, d] for d in real if errors[c, d]}
        out = join(out, gate(integral(t), c))
    for d, b in real.items():
        s = {empty: b}
        for c in binary:
            put(s, c, -errors[c, d])
        out = join(out, gate(integral(s), d))
    k, l = len(binary), len(real)
    assert norm(out) <= norm(real)+k*l+k*(l*l-l)+l*(k*k+k)
    return out


def random_cube(rng, n):
    return frozenset(i*s for i in range(1, n+1) for s in [rng.choice((-1, 0, 1))] if s)


def zero(p, c, x, weight):
    assert abs(x) not in map(abs, c)
    put(p, c, weight)
    put(p, c|{x}, -weight)
    put(p, c|{-x}, -weight)


def trials():
    rng = Random(1618)
    count = 0
    for n in range(2, 8):
        for _ in range(60):
            p = {}
            for _ in range(10):
                c = random_cube(rng, n-1)
                put(p, c, rng.randrange(-4, 4))
                x = rng.choice([j for j in range(1, n+1) if j not in map(abs, c)])
                zero(p, c, x, F(rng.randrange(-12, 13), rng.randrange(2, 9)))
            ans = integral(p)
            assert all(evaluate(p, a) == evaluate(ans, a) for a in assignments(n))
            count += 1
    print("integral functions", count)

    # Two complementary unit violations. Add arbitrary signed zero lists.
    for n in (6, 73):
        binary = {frozenset([1]): 1, frozenset([-1]): 1}
        real = {c: F(w) for c, w in binary.items()}
        for j in range(7):
            c = random_cube(rng, n-1)
            c = (c - {1, -1}) | {(-1)**j}
            zero(binary, c, n, (-1)**j*(2**120+j))
            zero(real, c, n, F(1, 2*j+3))
        ans = correct(binary, real)
        assert all(c & {1, -1} for c in ans)
        sample = assignments(n) if n == 6 else (
            frozenset(rng.choice((-i, i)) for i in range(1, n+1)) for _ in range(500))
        assert all(evaluate(ans, a) == 1 for a in sample)
        print("variables", n, "input width", max(map(len, real)),
              "integer mass", norm(binary), "corrected mass", norm(ans))


if __name__ == '__main__':
    trials()
