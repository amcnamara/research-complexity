"""Exact tests for the common scalar function count and differing controls."""
from itertools import product, combinations
from math import gcd


def rank(rows):
    """Rational row rank, using only integer operations."""
    basis = {}
    for v in rows:
        while any(v):
            i = next(i for i, x in enumerate(v) if x)
            if i not in basis:
                basis[i] = v
                break
            w = basis[i]
            v = [w[i]*x-v[i]*y for x, y in zip(v, w)]
            div = gcd(*v) or 1
            v = [x//div for x in v]
    return len(basis)


def cube(d):
    return list(product((0, 1), repeat=d))


def signal(d, p, v):
    # Right columns of the p block, multiplied by 2. All other payloads zero.
    free = [i for i in range(d) if i != p]
    t = v[p]
    D = {}
    for i in free:
        for b in (0, 1):
            D[i, b] = [(b-v[i])*(2-t)*(k == i) for k in range(d)]
    for c in (0, 1):
        w = 2-(1+c)*(2-t)
        D["gate", c, p] = [2*(c-t) if i == p else -w*(1+v[i]) for i in range(d)]
        for i in free:
            D["gate", c, i] = [w*(k == i) for k in range(d)]
    return D


def left(d, p, a):
    s = a[p]
    u = {(i, a[i]): 1+s for i in range(d) if i != p}
    u.update({("gate", s, i): 1 if i == p else 1+a[i] for i in range(d)})
    return u


def identities():
    total = 0
    for d in range(2, 6):
        points = cube(d)
        values = {v: [] for v in points}
        for p in range(d):
            blocks = []
            for v in points:
                D = signal(d, p, v)
                entries = [x for w in D.values() for x in w]
                blocks.append(entries)
                values[v].extend(entries)
                assert all(not any(D[l]) for l in left(d, p, v))
                for a in points:
                    u = left(d, p, a)
                    assert len(u) == 2*d-1
                    assert [sum(c*D[l][i] for l, c in u.items()) for i in range(d)] == [
                        2*(a[i]-v[i]) for i in range(d)]
                    total += 1
                # A single free-bit flip isolates the forced signal slot.
                for i in range(d):
                    if i != p:
                        a = tuple(x ^ (j == i) for j, x in enumerate(v))
                        private = set(left(d, p, a)) - set(left(d, p, v))
                        assert private == {(i, a[i])}
                        assert D[i, 0][i] == -2*v[i]+v[i]*v[p]
            assert rank(blocks) <= 2*d
        assert rank(values.values()) == 1+d+d*(d-1)//2
    return total


def restrictions():
    d = 3
    V = cube(d)
    pair = list(combinations(range(d), 2))
    # Affine masks, a single control, and all quadratic products.
    families = [[(1, *v) for v in V],
                [(1, *v, v[0]*v[1], v[0]*v[2]) for v in V],
                [(1, *v, *(v[i]*v[j] for i, j in pair)) for v in V]]
    count = 0
    for features in families:
        r = rank(features)
        size = {}
        dim = {}
        score = {}
        for B in range(1, 1 << len(V)):
            rows = [features[i] for i in range(len(V)) if B >> i & 1]
            size[B] = len(rows)
            dim[B] = rank(rows)
            # Exponentiate the density score multiplied by 4r, no floating point.
            score[B] = len(rows)**(4*r) << (d*(r-dim[B]))
        for U in size:
            if size[U]**4 < 2**(3*d):
                continue
            Y = max((B for B in size if B & U == B), key=score.get)
            assert size[Y]**2 >= 2**d
            for Z in size:
                if Z & Y == Z:
                    assert size[Z]**(4*r) << (d*(dim[Y]-dim[Z])) <= size[Y]**(4*r)
                    count += 1
    return count


def losses():
    # All nonempty restrictions of the three-bit cube.
    d = 3
    V = cube(d)
    features = [[x for p in range(d) for col in signal(d, p, v).values() for x in col]
                for v in V]
    count = 0
    for B in range(1, 1 << len(V)):
        idx = [i for i in range(len(V)) if B >> i & 1]
        q = max(len(J) for j in range(d+1) for J in combinations(range(d), j)
                if len({tuple(V[i][k] for k in J) for i in idx}) == 1 << j)
        assert rank(features[i] for i in idx) >= 1 + q + q*(q-1)//2
        count += 1
    return count


if __name__ == "__main__":
    print("signed identities", identities())
    print("conditional mass tests", restrictions())
    print("quadratic restrictions", losses())
