"""Exact all-rank checks for parity of pair products. Python standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations


def flats(n):
    """Generate each affine subspace once by the reduced basis of its direction."""
    for k in range(n + 1):
        for piv in combinations(range(n), k):
            tail = [j for j in range(n) if j not in piv]
            entries = [(i, j) for i, p in enumerate(piv) for j in tail if j > p]
            for mask in range(1 << len(entries)):
                rows = [1 << p for p in piv]
                for bit, (i, j) in enumerate(entries):
                    if mask >> bit & 1:
                        rows[i] |= 1 << j
                span = [0]
                for row in rows:
                    span += [x ^ row for x in span]
                for m in range(1 << len(tail)):
                    offset = sum(1 << j for bit, j in enumerate(tail) if m >> bit & 1)
                    yield k, tuple(x ^ offset for x in span)


def probabilities(t):
    """Densities on red and blue of the codimension-two flat, and on blue of x=0."""
    return F(t+2, 4*(t-1)), F(t-2, 4*(t+1)), F(2, t+1)


def prices(t, e):
    p, q, k = probabilities(t)
    # (red value, blue value, unit cost) of each averaged atom.
    one, cut, zero = (1, 1), (p, q), (0, k)
    if q*(1-e) >= p*e:
        mix = [(cut, (1-e)/p), (zero, (e-q*(1-e)/p)/k)]
    else:
        mix = [(cut, (1-2*e)/(p-q)), (one, e-q*(1-2*e)/(p-q))]
    assert [sum(v[j]*a for v, a in mix) for j in range(2)] == [1-e, e]
    paid = sum(abs(a) for _, a in mix)
    free = (1-2*e)/max(k, p-q)
    d0 = (t-1)*F(t+2, 2*t)*(1-e) - (t+1)*F(t-2, 2*t)*e
    d1 = (t-1)*F(t+6, 2*(t+2))*(1-e) - F(t+1, 2)*e
    assert paid == max(d0, d1)
    return paid, free


def check(r):
    t, n = 2**r, 2*r
    f = [(i & (i >> r)).bit_count() % 2 for i in range(t*t)]
    nr = sum(f)
    nb = len(f)-nr
    assert (nr, nb) == (t*(t-1)//2, t*(t+1)//2)
    profiles, dims, unique = set(), Counter(), set()
    for k, a in flats(n):
        unique.add(sum(1 << x for x in a))
        dims[k] += 1
        red = sum(f[i] for i in a)
        profiles.add((red, len(a)-red))
    assert sum(dims.values()) == len(unique)
    assert [dims[k] for k in range(n+1)] == [
        int(gaussian(n, k)) * 2**(n-k) for k in range(n+1)]
    p, q, b = probabilities(t)
    assert (p*nr, q*nb) in profiles and (0, b*nb) in profiles
    for red, blue in profiles:
        y = F(red+blue, t*t)
        z = F(blue-red, t)
        assert -F(1, 2) <= z <= 1 and abs(z) <= t*y
        assert y <= F(1, 4) or z >= 0
        assert abs(2*y-z) <= 1
        assert abs(2*t*y-(t+4)*z) <= t+2
        assert abs(F(red, nr)-F(blue, nb)) <= max(b, p-q)
    # Check the involutions used to justify orbit averaging.
    for w in range(t*t):
        image = []
        for u in range(t*t):
            flip = 1 ^ f[u] ^ f[u ^ w]
            image.append(u ^ (w if flip else 0))
        for u, v in enumerate(image):
            assert image[v] == u and f[u] == f[v]
            if f[u] == f[u ^ w]:
                assert v == u ^ w
            assert all((image[u ^ x] ^ image[0]) == (v ^ image[x])
                       for x in range(t*t))
    print(f"r={r}, counts by dimension", list(dims.values()), "paid/free",
          [tuple(map(str, prices(t, e))) for e in (F(0), F(1, 3), q/(p+q), F(1, 2))])


def gaussian(n, k):
    result = F(1)
    for j in range(k):
        result *= F(2**n - 2**j, 2**k - 2**j)
    return result


if __name__ == "__main__":
    for r in (1, 2, 3):
        check(r)
    for r in range(1, 20):
        t = 2**r
        p, q, _ = probabilities(t)
        for e in [F(i, 100) for i in range(51)] + [q/(p+q)]:
            prices(t, e)
