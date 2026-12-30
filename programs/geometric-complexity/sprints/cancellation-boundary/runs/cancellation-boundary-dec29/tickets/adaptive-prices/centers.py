"""Exact finite tests for center.md. No inference from these sizes to (4)."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, log, sqrt


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def combine(x, y, w=1):
    return tuple(a + w * b for a, b in zip(x, y, strict=True))


def mid(x, y):
    return tuple((a + b) * F(1, 2) for a, b in zip(x, y, strict=True))


def slices():
    count = 0
    for k in (1, 2, 3, 4):
        scale = F(1, 64*k**3)
        for z in product([-3, -1, 0, 1, 4], repeat=k):
            p = [v for x in z for v in (1+scale*x, 1-scale*x, -2, -2)]
            # Include the two spare positions of a length 4k+3 chain.
            p.extend((k*scale, F(0), F(0)))
            first = sum(max(0, t-1) for t in p)
            second = sum(max(-1, t) for t in p)
            assert (first, second) == (scale*sum(map(abs, z)), k*scale)
            count += 1
    for k in (2, 3):
        scale = F(1, 64*k*(k*3)**2)
        base = 2 - F(1, k) - scale
        rows = [(x, y, -x-y) for x, y in product((-1, 0, 1), repeat=2)]
        for z in product(rows, repeat=k):
            maxima = [max(base+scale*t for t in row) for row in z]
            first = 1 + sum(max(0, t) for t in maxima)
            second = sum(max(2, t) for t in maxima)
            assert first - second == scale*(sum(map(max, z))-k)
            count += 1
    return count


def projection():
    """Two blocks, two rows each. One observation mixes all four rows."""
    u = (1, 1, -2, -1, 0, 1, 2, -1, -1, 0, 1, -1)
    norm = dot(u, u)
    moments = 0
    count = 0
    for i in range(2):
        for a, b in product(range(3), repeat=2):
            vec = [F(0)]*12
            for j, choice in enumerate((a, b)):
                for h in range(3):
                    vec[6*i+3*j+h] = (h == choice) - F(1, 3)
            w = combine(vec, u, -dot(vec, u)/norm)
            assert dot(u, w) == 0
            e = dot(w, w)/2
            support = sum(max(w[j:j+3]) for j in (6*i, 6*i+3))/2
            assert 0 <= e == dot(vec, w)/2 <= support
            moments += e / 9
            count += 1
    # Row-centering leaves eight dimensions, and the query removes one.
    assert moments == F(7, 6)
    return count


def transcript(x):
    # Query a row difference first. At zero ask the other row difference.
    # Otherwise use the first real answer itself to steer a dense direction.
    a = x[0]-x[3]
    b = x[6]-x[9] if a == 0 else sum(x) + a*x[0]
    return a, b


def rows(d, a, cross):
    result = ()
    for i in range(2):
        s = a[i] + cross*a[1-i]
        result += (s+d[i], s-d[i], -2*s)*2
    assert transcript(result) == (0, 0)
    return result


def branch(x, i):
    return sum(max(x[j:j+3]) for j in (6*i, 6*i+3))/2


def target(x):
    addition = max(x[0]+x[7], x[1]+x[6], F(2)) + abs(x[0]-x[6])
    return addition + sum(max(0, branch(x, i)-1) for i in (0, 1))


def ties():
    """Cross coupling and nonunique row winners exactly on the tie set."""
    chords = gaps = curved = 0
    assert transcript((F(1, 2),)+(0,)*11) == (F(1, 2), F(3, 4))
    params = list(product((F(-1, 8192), 0, F(1, 8192)), repeat=2))
    step = F(1, 2048)
    for cross in (F(-1, 1024), F(1, 1024), F(0)):
        def chart(d):
            r, s = (1-abs(v) for v in d)
            a = ((r-cross*s)/(1-cross**2), (s-cross*r)/(1-cross**2))
            x = rows(d, a, cross)
            assert all(branch(x, i) == 1 for i in range(2))
            # H = 8 and U = 32 dominate the test slopes and motion.
            return a, x, target(x) - 512*sum(a)

        for left, right in product(params, repeat=2):
            a, x, f = chart(left)
            b, y, g = chart(right)
            c, z, h = chart(mid(left, right))
            delta = combine(c, mid(a, b), -1)
            assert sum(map(abs, delta)) <= 2*sum(delta)
            u = mid(x, tuple(-v for v in y))
            change = target(combine(z, u)) + target(combine(z, u, -1)) - 2*target(z)
            assert 0 <= change <= f+g-2*h
            curved += any(delta)
            chords += 1
        for d in params:
            a, x, _ = chart(d)
            words = {s: rows(d, combine(a, s, step), cross)
                     for s in product((-1, 1), repeat=2)}
            for s, t in combinations(words, 2):
                hamming = sum(i != j for i, j in zip(s, t))
                y, z = words[s], words[t]
                assert 16*(target(y)+target(z)-2*target(mid(y, z))) >= 13*step*hamming
                gaps += 1
    assert curved > 0
    return chords, curved, gaps


def budgets():
    count = 0
    for logk, t, N, order in product((48, 64, 100), (1, 2, 40), (2, 16), (1, 3)):
        k = g = 2**logk
        m = g*k
        L = 2**(t-1)
        V = m**order
        E = L*(2*V+1)**2
        B = ceil(sqrt(2*log(8*N*g*E)))
        assert k >= (64*N*t*B)**2
        assert t == 1 or g >= 2**28*N**2*t**2
        p = g//(4*N)
        assert 4*(2*t-1)**2 * 4*N*512**2 < p-1
        for D in (m, m*(m-1)):
            H = 2*D*(1+m)
            U = 8*t*N*k
            A = 5*H*U*t
            tau = F(1, 2**20*D*E*A*U*V)
            eta = tau/(1024*U**2*V*H)
            assert 2048*D*E*A*tau**2 <= tau/(512*U*V)
            assert tau/(64*U*V) + 9*H*eta*U < tau/(4*U*V)
            assert (3+5)*eta/256 <= eta/16
            count += 1
    return count


if __name__ == "__main__":
    print("slice evaluations", slices())
    print("projection examples", projection())
    print("chords, nonzero midpoint defects, sign gaps", ties())
    print("budget cases", budgets())
