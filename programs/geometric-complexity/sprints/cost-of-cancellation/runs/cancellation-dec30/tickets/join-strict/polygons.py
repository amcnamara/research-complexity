"""Only finite controls. No sample is asserted to avoid the exceptional varieties."""
from itertools import product
from math import isqrt


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def neg(a):
    return -a[0], -a[1]


def plus(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(c, a):
    return c*a[0], c*a[1]


def exposed(P, v):
    scores = [dot(p, v) for p in P]
    w = max(scores)
    return w, {i for i, s in enumerate(scores) if s == w}


def check(m):
    # Work with a common denominator and perturb the lengths independently.
    P = [(i, i*i) for i in range(m)]
    edges = [plus(b, neg(a)) for a, b in zip(P, P[1:]+P[:1])]
    a, b = edges[-2:]
    determinant = det(a, b)
    assert determinant == (m-1)*(m-2)
    denominator = 16*m*m
    raw = [denominator//2 + ((i*i+3*i+11) % m) for i in range(m-2)]
    target = (0, 0)
    for n, e in zip(raw, edges[:-2]):
        target = plus(target, scale(-n, e))
        assert max(abs(det(a, e)), abs(det(e, b))) <= 2*determinant
    lengths = [n*determinant for n in raw] + [det(target, b), det(a, target)]
    D = denominator*determinant
    assert all(0 < n < D for n in lengths)
    Y, R = [(0, 0)], [(0, 0)]
    for n, e in zip(lengths, edges, strict=True):
        Y.append(plus(Y[-1], scale(n, e)))
        R.append(plus(R[-1], scale(D-n, e)))
    assert Y.pop() == R.pop() == (0, 0)
    assert all(plus(y, r) == scale(D, p) for p, y, r in zip(P, Y, R, strict=True))
    assert all(Y[i+1][0]-Y[i][0] == lengths[i] for i in range(m-2))
    # Even the addition of another copy of the pyramid can place a
    # parallel segment on every wall. Recover the vertex from the sum.
    for i, y in enumerate(Y):
        v = (2*i, -1)
        h, labels = exposed(Y, v)
        assert labels == {i}
        scores = [0] + [dot(v, x)-h for x in Y]
        assert {j for j, s in enumerate(scores) if s == max(scores)} == {0, i+1}
        direction = (*scale(2, y), 2*D)
        assert scale(D, direction[:2]) == scale(direction[2], y)
    h, c = m//2, m-1
    ends = {(x+a, z+c*a) for x, z in P[:h] for a in (0, c-2*x)}
    assert ends == set(P)
    probes = list(product(range(-4, 5), repeat=2))
    probes += [(2*i, -1) for i in range(m)] + [(e[1], -e[0]) for e in edges]
    ties = 0
    for v in probes:
        h, hp = exposed(P, v)
        y, yp = exposed(Y, v)
        z, zp = exposed(R, v)
        assert y + z == D*h and yp == zp == hp
        # Adding R inside the offset test changes the switching price.
        if z > 0:
            assert -y + y == 0 < -y + D*h
            assert max(0, -D*h + D*h) < max(0, -D*h + y) + z
        # Test the whole tied pyramid face, even with a segment coupling t and v.
        for t in (-y-1, -y, -y+1):
            target_labels = set(yp) if t+y >= 0 else set()
            if t+y <= 0:
                target_labels.add(-1)
            scores = [0]+[t + dot(v, p) for p in Y]
            extra = (0, t+v[0]-2*v[1])
            best = max(scores)+max(extra)
            expected = {(i-1, j) for i, s in enumerate(scores)
                        for j, e in enumerate(extra)
                        if s+e == best}
            assert expected == {(i, j) for i in target_labels for j, e in enumerate(extra)
                                if e == max(extra)}
            ties += len(target_labels) >= 2
    return 3*len(probes), ties


def parameter_bound(k):
    M = (1 << k)-2
    # n(g) = g*(g+5)/2. Largest g giving strictly fewer parameters.
    g = (isqrt(25+8*(M-1))-5)//2
    assert g*(g+5)//2 < M <= (g+1)*(g+6)//2
    assert k+1 <= g
    return g+1


def lift_bound(k):
    m = 1 << k
    b = isqrt(4*(m+1)-1)-4
    assert (b+4)**2 < 4*(m+1) <= (b+5)**2
    # Maximize the concave parameter count at an integer by the vertex.
    for d in {(b+2)//2, (b+3)//2}:
        n = (b-d)*(d+1)+3*d
        assert 4*(n+3) <= (b+4)**2 and n < m-2
    return b+1


def rescaling():
    # Exhaust all signs on two independent two-cell systems.
    count = 0
    for values in product(range(-3, 4), repeat=4):
        left, right = values[:2], values[2:]
        if any(a*b < 0 for a, b in product(left, right)):
            continue
        sums = [a+b for a, b in product(left, right)]
        if min(sums) < 0 < max(sums):
            assert not any(left) or not any(right)
            count += 1
    return count


if __name__ == "__main__":
    data = [check(2**k) for k in range(2, 9)]
    print("Pyramid probes and tied target faces:", *map(sum, zip(*data)))
    bounds = [parameter_bound(k) for k in range(6, 65)]
    print("Physical lower thresholds at k = 6, 10, 20, 64:",
          *(bounds[i-6] for i in (6, 10, 20, 64)))
    lifts = [lift_bound(k) for k in range(6, 65)]
    print("Lift lower thresholds at k = 6, 10, 20, 64:",
          *(lifts[i-6] for i in (6, 10, 20, 64)))
    print("Independent sign systems with both signs:", rescaling())
