"""Check (13)–(17) with exact integer and rational arithmetic.

The finite cut oracle and contraction checks adapt the local dense-mixtures
test at a0c320a9119cef4bd00340f5f7f9a1380935db55 for an unshifted output.
"""
from fractions import Fraction as Q
from itertools import product
from random import Random


def subsets(n):
    return [tuple(i for i in range(n) if s >> i & 1) for s in range(1 << n)]


def check(x, b, c, unit, step, shift, rounds):
    p, q = len(b), len(c)
    xt = list(zip(*x))

    def cut(s, t):
        return sum(x[a][j] for a in s for j in t)-sum(b[a] for a in s)-sum(c[j] for j in t)

    cuts = [(cut(s, t), s, t) for s in subsets(p) for t in subsets(q)]
    opt = max(v for v, s, t in cuts)
    winners = [(s, t) for v, s, t in cuts if v == opt]

    def rank(z, k):
        return [min(k, max(0, (v+unit//2)//unit)) for v in z]

    def order(z):
        return sorted(range(len(z)), key=z.__getitem__)

    def errors(x, b, t, z):
        # Four times the error so all arithmetic is integral.
        return sum(max(0, 4*abs(v-(len(t)*unit+w-sum(row[j] for j in t)))
                       - abs(w-sum(row[j] for j in t)))
                   for row, w, v in zip(x, b, z))

    def progress(z, y):
        return [errors(x, b, t, z)+errors(xt, c, s, y) for s, t in winners]

    def new(x, b, z, y):
        pi = order(y)
        h = rank(z, len(y))
        return [w-sum(row[j]-unit for j in pi[:k]) for row, w, k in zip(x, b, h)]

    def fine(z):
        rounded = [((v-shift)//step)*step for v in z]
        assert all(0 <= v-r <= 2*step for v, r in zip(z, rounded))
        return rounded

    def test(x, b, c, z, y):
        h, pi = rank(z, len(y)), order(y)
        d = [sum(row[j] for j in pi[:k])-w for row, k, w in zip(x, h, b)]
        e = [sum(row[j] for row, k in zip(x, h) if k < l)-c[j] for l, j in enumerate(pi, 1)]
        return max(sum(e[:l])+sum(v if k < l else max(v, 0) if k == l else 0
                                  for k, v in zip(h, d)) for l in range(len(y)+1))

    z, y = fine(b), fine(c)
    err = progress(z, y)
    for _ in range(rounds):
        z, y = fine(new(x, b, z, y)), fine(new(xt, c, y, z))
        now = progress(z, y)
        assert all(8*h <= g+64*(p+q)*step for g, h in zip(err, now))
        err = now
    assert all(4*e < unit for e in err)
    assert max(test(x, b, c, z, y), test(xt, c, b, y, z)) == opt
    return (1, len(winners), int(opt > 0))



def wave(value, step):
    z = value % (2*step)
    return min(z, 2*step-z)


def interpolation():
    # Work on [0,1]. Check both the folded distance and the interpolant.
    seen = 0
    for i in range(1025):
        x = Q(i, 1024)
        t, z = x, x
        for k in range(1, 9):
            step = Q(1, 2**k)
            t = min(2*t, 2-2*t)
            z -= t*step**2
            left = (x//step)*step
            assert z == left**2 + (x-left)*(2*left+step)
            assert t*step == wave(x, step)
            assert 0 <= z-x**2 <= step**2/4
            seen += 1
    return seen


def chords():
    # Pythagorean unit directions, including tangencies and constant coordinates.
    # The scalar derivative check works between every pair of grid knots.
    rng = Random(123)
    tests = 0
    for v in [(1, 0), (0, 1), (Q(3, 5), Q(-4, 5)), (Q(5, 13), Q(12, 13))]:
        assert sum(a*a for a in v) == 1
        for _ in range(30):
            x = [Q(rng.randrange(-128, 129), 64) for _ in v]
            t0 = -sum(a*b for a, b in zip(v, x))
            mesh = Q(1, 256)
            width = Q(1, 64)
            for j in range(-32, 33):
                t = Q(3*j+1, 97)
                y = [b+a*t for a, b in zip(v, x)]
                slope = sum(a*(2*(b//mesh)*mesh+mesh) for a, b in zip(v, y))
                assert abs(slope-2*(t-t0)) <= width/2
                if abs(t-t0) >= width:
                    assert abs(4*11*slope/width) >= 6*11
                tests += 1
    return tests


def trials():
    rng = Random(1703)
    unit = 2**24
    totals = [0, 0, 0]

    def test(x, b, c):
        n = 1+len(b)+len(c)
        step = unit//(4096*n)
        # Include both ends of the permitted phase range as adverse values.
        coords = b+c+[u for row in x for u in row]
        mapped = wave(sum(u*u for u in coords)+13, step)
        for shift in (0, step, mapped):
            for i, v in enumerate(check(x, b, c, unit, step, shift, 2*n.bit_length()+3)):
                totals[i] += v

    for signs in product((-1, 1), repeat=4):
        x = [[unit+v*unit//128 for v in row] for row in (signs[:2], signs[2:])]
        for bits in product((0, 1), repeat=4):
            flow = [[bits[2*a+j]*x[a][j] for j in range(2)] for a in range(2)]
            b = list(map(sum, flow))
            c = [sum(x[a][j]-flow[a][j] for a in range(2)) for j in range(2)]
            test(x, b, c)
            # Change one of the amounts but preserve the total.
            b[0] += unit//5
            c[0] -= unit//5
            test(x, b, c)
    for _ in range(240):
        x = [[unit+rng.randint(-unit//128, unit//128) for _ in range(3)] for _ in range(3)]
        b = [rng.randrange(sum(row)+1) for row in x]
        c = [rng.randrange(sum(row)+1) for row in zip(*x)]
        test(x, b, c)
    return tuple(totals)


if __name__ == "__main__":
    print("tent and interpolation identities", interpolation())
    print("directional derivatives", chords())
    print("cut checks, maximizers, positive deficits", trials())
