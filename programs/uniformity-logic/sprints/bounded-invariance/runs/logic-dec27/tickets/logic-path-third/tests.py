"""Exact finite checks of the three-call identities on a nonuniform partition."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-adaptive"))
from coupling import orbits

# Consecutive compressed addresses store each two-element orbit as a pair.
pairs = [o for o in orbits(2) if len(o) == 2]
w = len(pairs)
n = 2*w
U = (1 << n)-1
full = (1 << w)-1
parts = range(4)
sizes = (5, 7, 12, 11)
weights = tuple(Q(k, sum(sizes)) for k in sizes)
assert n == 12 and factorial(7) == sum(sizes)*144


def bit(x, j):
    return (x >> j) & 1


def bits(x):
    while x:
        k = x & -x
        yield k
        x -= k


def masks(x):
    y = x
    while True:
        yield y
        if y == 0:
            break
        y = (y-1) & x


def program(b, r, read):
    """First three parts use selectors. The fourth detects every defect."""
    if b == 0:
        target = 1 + (r+read(0)) % 5
    elif b == 1:
        s = (r+1) % w
        target = (s + 2 + read(2*s+(r % 2))) % w
    elif b == 2:
        # One branch repeats its first call.
        target = (r//2 + 2*read(r)) % w
    elif r < w:
        target = r
    else:
        return 0
    return read(2*target) ^ read(2*target+1)


def count(x):
    return tuple(sum(program(b, r, lambda j: bit(x, j)) for r in range(sizes[b]))
                 for b in parts)


def occurrences(b):
    c = Counter()
    for r in range(sizes[b]):
        addresses = set()
        for y in (0, 1):
            calls = []

            def read(j):
                calls.append(j)
                return y

            program(b, r, read)
            assert len(calls) <= 3
            addresses.update(calls)
        c.update(addresses)
    return [Q(c[j], sizes[b]) for j in range(n)]


def g(p):
    return 2*p*(1-p)


def weighted(v):
    return sum(x*y for x, y in zip(weights, v))


def cube():
    data = [count(x) for x in range(U+1)]
    eps = Q(0)
    inv = 0
    for x, row in enumerate(data):
        delta = Q(sum(bit(x, j) ^ bit(x, j+1) for j in range(0, n, 2)), 16)
        D = weighted(g(Q(h, k)) for h, k in zip(row, sizes))
        assert (0 < sum(row) < sum(sizes)) == (D > 0) == (delta > 0)
        if delta:
            eps = max(eps, abs(D/delta-1))
        else:
            assert sum(row) == 0
            inv += 1
    assert inv == 64
    print("5040 ranks, part sizes", [144*s for s in sizes],
          "4096 tables modulo four unused bits, epsilon", eps)
    return data


def complement(data):
    # Subset sums give the two conditional midpoint counts for every freeze set.
    for b in parts:
        k = sizes[b]
        p = [row[b] for row in data]
        A2 = [p[1 << x]+p[U ^ (1 << x)] for x in range(n)]
        z = [p[t]+p[U ^ t] for t in range(U+1)]
        sums = z[:]
        # Unnormalized Walsh coefficients of k*(1-2p_b) and their subset sums.
        coeff = [k-2*v for v in p]
        for key in bits(U):
            for t in masks(U ^ key):
                sums[t | key] += sums[t]
                a, c = coeff[t], coeff[t | key]
                coeff[t], coeff[t | key] = a+c, a-c
        assert all(val == 0 or t.bit_count() <= 3 for t, val in enumerate(coeff))
        norm = sum(v*v for v in coeff)
        assert norm == (1 << n)*sum((k-2*v)**2 for v in p)
        pair = [v if t.bit_count() == 2 else 0 for t, v in enumerate(coeff)]
        for key in bits(U):
            for t in masks(U ^ key):
                pair[t | key] += pair[t]
        for F in range(U+1):
            out = U ^ F
            derivative = sum(A2[key.bit_length()-1] for key in bits(out))
            assert 4*sums[out] == (1 << out.bit_count())*(derivative+z[F])
            assert (sum(A2)-derivative-z[F])*(1 << n) == 4*pair[F]
            assert pair[F]**2 <= comb(F.bit_count(), 2)*norm
            assert 0 <= z[F] <= 2*k
    print("paired and Walsh identities on all", len(sizes)*(1 << n), "part and freeze-set choices")


def poly(coeff, x):
    value = 0
    for a in reversed(coeff):
        value = x*value+a
    return value


def check(data):
    ell = [occurrences(b) for b in parts]
    theta = Q(1, 2)
    F = sum(1 << j for j in range(n) if max(row[j] for row in ell) > theta)
    assert 0 < F < U
    print("shared freeze", [j for j in range(n) if bit(F, j)])
    free = U ^ F
    Uerr = {}
    slopes = {}
    cubics = 0
    for T in range(full+1):
        domain = sum(3 << (2*j) for j in range(w) if bit(T, j)) & free
        m = domain.bit_count()
        by_size = [[0]*(n+1) for _ in parts]
        square = [0]*len(sizes)
        for x in masks(domain):
            for b, h in enumerate(data[x]):
                by_size[b][x.bit_count()] += h
                square[b] += h*h
        err, slope = [], []
        for b in parts:
            k = sizes[b]
            # Directly expand the expectations as sums of t^j (1-t)^(m-j).
            C = [Q(0)]*(n+1)
            for j, h in enumerate(by_size[b]):
                for l in range(m-j+1):
                    C[j+l] += Q(h*comb(m-j, l)*(-1)**l, k)
            assert C[0] == 0 and not any(C[4:])
            a, v, c = C[1:4]
            cubics += int(c != 0)
            assert a == Q(sum(data[x][b] for x in bits(domain)), k)
            slope.append(a)
            mean = Q(sum(by_size[b]), k << m)
            assert poly(C, Q(1, 2)) == mean
            variance = Q(square[b], (k*k) << m)-mean*mean
            assert 0 <= variance <= sum(ell[b][j]**2 for j in range(n)
                                        if bit(domain, j))/4
            err.append((2*mean-a)**2)
            J = []
            for j in range(7):
                y = poly(C, Q(j, 6))
                J.append(y-y*y)
            fourth = (175, -930, 2055, -2420, 1605, -570, 85)
            sixth = (1, -6, 15, -20, 15, -6, 1)
            assert 6**4*sum(x*y for x, y in zip(J, fourth)) == -720*(v*v+2*a*c)
            assert 6**6*sum(x*y for x, y in zip(J, sixth)) == -720*c*c
        slopes[T] = slope
        Uerr[T] = weighted(err)
    assert cubics > 0
    for b in parts:
        total = slopes[full][b]
        ss = [slopes[1 << j][b] for j in range(w)]
        assert all(slopes[T][b] == sum(slopes[x][b] for x in bits(T)) for T in slopes)
        cross = 4*sum(slopes[T][b]*slopes[full ^ T][b] for T in slopes)/(1 << w)
        assert (total-max(ss))**2 <= cross == total*total-sum(x*x for x in ss)
    W = []
    for j in range(7):
        z = Q(j, 6)
        W.append(sum(Uerr[T]*z**T.bit_count()*(1-z)**(w-T.bit_count()) for T in Uerr))
    row = (-1764, 4320, -5400, 4800, -2700, 864, -120)
    coef = 6*sum(x*y for x, y in zip(W, row))/720
    assert coef == sum(Uerr[x] for x in bits(full)) > 0
    print("nonzero cubics", cubics, "all 64 cuts, isolated squared residual", coef)


def gap():
    steps = 0
    for k in range(1, 41):
        for d in range(1, k+1):
            for x in range((k-d)//2+1):
                for y in range(min(k+1, x+d)):
                    if 4*y*(k-y) <= k*k-d*d:
                        assert 2*y <= k-d
                        steps += 1
            # A jump equal to the gap can cross from one endpoint to the other.
            if not (k-d) % 2:
                x, y = (k-d)//2, (k+d)//2
                assert y-x == d and 4*y*(k-y) == k*k-d*d and 2*y > k-d
    print("allowed steps", steps, "and equality control")


if __name__ == "__main__":
    results = cube()
    complement(results)
    check(results)
    gap()
