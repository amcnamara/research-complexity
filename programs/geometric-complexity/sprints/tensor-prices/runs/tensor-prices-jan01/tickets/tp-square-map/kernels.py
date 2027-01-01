"""Exact small controls for one-cut versus fully synthetic extensions."""
from itertools import combinations, product
from math import prod

P = 1009


def rank(rows):
    basis = {}
    for row in rows:
        v = [x % P for x in row]
        for j in range(len(v)):
            if v[j] == 0:
                continue
            if j in basis:
                v = [(a-v[j]*b) % P for a, b in zip(v, basis[j])]
            else:
                inv = pow(v[j], -1, P)
                basis[j] = [inv*x % P for x in v]
                break
    return len(basis)


def mul(u, v):
    a, b = u
    c, d = v
    return a*c-b*d, a*d+b*c


def energy(u):
    return sum(a*a for a in u)


def sign_model(n=6):
    # Every mapped amplitude still misses at least one of two first differences.
    X = list(product((0, 1), repeat=n))
    linear = [[1]+[1-2*b for b in x] for x in X]
    labels = list(combinations(range(n+1), 2))
    assert rank([[1]+[s[i]*s[j] for i, j in labels] for s in linear]) == 1+len(labels)
    count = 0
    for i, j in combinations(range(n), 2):
        for x in X:
            if x[i] or x[j]:
                continue
            sums = [0]*(n+1)
            for a, b in product((0, 1), repeat=2):
                y = list(x)
                y[i], y[j] = a, b
                signs = [1]+[1-2*bit for bit in y]
                wt = (-1)**(a+b) * 2**(2-a-b) * 2**sum(y)
                sums = [s+wt*v for s, v in zip(sums, signs)]
            assert not any(sums)
            count += 1
    return count


def tilted():
    # Three groups, each with two independent tilt columns and six sign columns.
    X = list(product((0, 1), repeat=3))
    g = [prod(p**b for p, b in zip((2, 3, 5), x)) for x in X]
    u = list(zip([1]*len(X), g))
    tags = [[1]+[1-2*b for b in x] for x in X]
    A = [[a*z for a in v for z in s] for v, s in zip(u, tags)]
    assert rank(A) == 8
    assert rank([[a, b] for a, b in u]) == 2
    # Six independent vectors of the exact kernel of the baseline.
    K = []
    for i in range(2, len(g)):
        k = [g[1]-g[i], g[i]-g[0]]+[0]*(len(g)-2)
        k[i] = g[0]-g[1]
        assert sum(k) == sum(x*y for x, y in zip(k, g)) == 0
        K.append(k)
    assert rank(K) == 6
    look = {}
    for x, y, z in product(range(8), repeat=3):
        phase = mul(mul(u[x], u[y]), u[z])
        v = [p*s for s in tags[x]+tags[y][1:]+tags[z][1:] for p in phase]
        assert energy(v) == 10 * prod(energy(u[i]) for i in (x, y, z))
        assert energy(v[:2]) * 10 == energy(v)
        look[x, y, z] = v
    # Each individual exterior evaluation has constant normalized Gram.
    for a, b in product(range(8), repeat=2):
        ref = sum((s*t for s, t in zip(tags[a], tags[b]))) + 6
        ref *= sum(s*t for s, t in zip(u[a], u[b]))
        for y, z in product(range(8), repeat=2):
            inner = sum(s*t for s, t in zip(look[a, y, z], look[b, y, z]))
            assert inner == ref * energy(u[y])*energy(u[z])
    combos = 0
    for k, l, z in product(K, K, range(8)):
        v = [0]*20
        for x, y in product(range(8), repeat=2):
            if k[x]*l[y]:
                v = [a+k[x]*l[y]*b for a, b in zip(v, look[x, y, z])]
        assert not any(v)
        combos += 1
    return len(look), 8**4, combos


if __name__ == "__main__":
    print("Signed double differences:", sign_model())
    print("Tilted lengths, individual pairings, simultaneous zeros:", tilted())
