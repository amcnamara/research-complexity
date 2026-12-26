"""Finite stress test of the two transports and final signed repairs.

The input is synthetic coherent signed pin data. Word capacities and the
large-length estimates are mathematical premises, not simulated here.
"""
from fractions import Fraction as Rat
from math import ceil, comb, prod
from random import Random


def correction(src, q, stop):
    """Constant quotient after moving the sources below stop to spaced nodes."""
    n = len(src)-1
    v = list(map(Rat, src[:stop])) + [Rat(0)]*(n+1-stop)
    nodes = range(stop, stop+2*q, 2)
    for j in range(stop):
        for y in nodes:
            l = prod(Rat(j-x, y-x) for x in nodes if x != y)
            v[y] -= src[j]*(-1)**(y-j)*l
    for h in range(n-q+1):
        for s in range(1, q+1):
            v[h+s] -= v[h]*comb(q, s)
    assert not any(v[n-q+1:])
    assert all(x.denominator == 1 for x in v[:stop])
    return list(map(round, v[:n-q+1]))


def experiment(q, seed):
    r, stop = 4*q, q+2
    n = r+q
    rng = Random(seed)
    rand = lambda: rng.randint(-10**6, 10**6)
    # D=(1+z)W, M=QzW, the sum of the tree incidences is zD'-M.
    w = [0]+[rand() for _ in range(n-2)]+[0, 0]
    d = [w[j]+w[j-1] for j in range(n+1)]
    m = [q*w[j-1] for j in range(n+1)]
    yy = [[rand() for _ in range(r-1)] for _ in range(n+1)]
    yy[0] = yy[n] = [0]*(r-1)
    for j in range(n+1):
        yy[j] = yy[j] + [j*d[j]-m[j]-sum(yy[j])]

    def change(h, s, count, incidences):
        assert 0 <= h <= r and 0 <= s <= q
        assert sum(incidences) == h*count
        j = h+s
        b = comb(q, s)
        d[j] -= b*count
        m[j] -= s*b*count
        for i, x in enumerate(incidences):
            yy[j][i] -= b*x

    def both(vec):
        return [x+y for x, y in zip(correction(vec, q, stop),
                                    correction(vec[::-1], q, stop)[::-1])]

    counts = both(d)
    incs = [both(list(z)) for z in list(zip(*yy))[:-1]]
    for h, c in enumerate(counts):
        y = [z[h] for z in incs]
        y.append(h*c-sum(y))
        for s in range(q+1):
            change(h, s, c, y)
    for j in range(n):
        assert m[j]+m[j+1] == q*d[j]
    for j in [*range(stop), *range(n-stop+1, n+1)]:
        assert d[j] == m[j] == 0 and not any(yy[j])

    for j in range(stop, n-stop+1):
        dual = 2*j > n
        weight = min(j, n-j)

        def data():
            if dual:
                return -d[j], m[j]-q*d[j], [x-d[j] for x in yy[j]]
            return d[j], m[j], yy[j].copy()

        def column(s, c, y):
            h = weight-s
            assert sum(y) == h*c
            if dual:
                change(r-h, q-s, -c, [x-c for x in y])
            else:
                change(h, s, c, y)

        s = rng.randrange(2, q-1)
        a, g, y = data()
        u = (s+1)*a-g
        z = [(weight-s)*u] + [0]*(r-1)
        for col, c, v in [(s, u, z), (s+1, g-s*a, [x-t for x, t in zip(y, z)])]:
            b = comb(q, col)
            c = ceil(Rat(c, b))
            tail = [round(Rat(x, b)) for x in v[1:]]
            column(col, c, [(weight-col)*c-sum(tail), *tail])
        _, g, _ = data()
        t, rem = divmod(-g, q)
        assert rem == 0 and 0 <= t <= comb(q, s)+comb(q, s+1)
        column(1, -t, [-t]*(weight-1)+[0]*(r-weight+1))
        a, g, y = data()
        assert g == 0
        column(0, a, y)
    assert not any(d) and not any(m) and not any(any(z) for z in yy)
    return n-2*stop+1


if __name__ == "__main__":
    tested = [experiment(q, seed) for q in range(4, 13) for seed in range(4)]
    print("synthetic arrays", len(tested), "repaired weights", sum(tested))
