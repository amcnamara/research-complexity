"""Exact finite checks for projection.md. Use integer masses throughout."""

from collections import Counter
from itertools import combinations, product
from random import Random


def walsh(v):
    values = v.copy()
    w = 1
    while w < len(v):
        for base in range(0, len(v), 2*w):
            for i in range(base, base+w):
                a, b = values[i], values[i+w]
                values[i], values[i+w] = a+b, a-b
        w *= 2
    return values


def norm(x):
    return sum(v*v for v in x)


def adjacency(v, d):
    return sum(x*v[i ^ (1 << j)] for i, x in enumerate(v) for j in range(d))


def check(laws, d, q):
    k, size = len(laws), 1 << d
    assert all(sum(f) > 0 and len(f) == size and min(f) >= 0 for f in laws)
    total = list(map(sum, zip(*laws)))
    mass = sum(map(norm, laws))
    assert norm(total) == mass
    assert adjacency(total, d) <= d*mass
    low = diag = pairmass = 0
    for x, y in combinations(laws, 2):
        z = [a-b for a, b in zip(x, y)]
        vals = walsh(z)
        assert norm(vals) == size*norm(z)
        below = sum(a*a for t, a in enumerate(vals) if t.bit_count() <= q)
        c = adjacency(z, d)
        assert c*size == sum((d-2*t.bit_count())*a*a for t, a in enumerate(vals))
        assert c*size <= (d-2*(q+1))*norm(vals)+2*(q+1)*below
        low += below
        diag += c
        pairmass += norm(z)
    assert pairmass == (k-1)*mass
    assert diag == k*sum(adjacency(x, d) for x in laws)-adjacency(total, d)
    assert diag >= -d*mass
    assert 2*(q+1)*low >= ((2*(q+1)-d)*k-2*(q+1))*mass*size
    return low


def examples():
    for h, copies in ((2, 1), (2, 2), (3, 1)):
        k = 1 << h
        d = (k-1)*copies
        q = d//2
        table = [[0]*(1 << d) for _ in range(k)]
        for x in range(1 << d):
            label = 0
            for i in range(d):
                if x >> i & 1:
                    label ^= 1 + i % (k-1)
            table[label][x] = 1
        assert not check(table, d, q)
        assert check(table, d, q+1)
        assert (2*(q+1)-d)*k == 2*(q+1)
        for selected in combinations(range(d), q):
            mask = sum(1 << i for i in selected)
            signatures = [Counter(x & mask for x, v in enumerate(row) if v) for row in table]
            assert all(s == signatures[0] for s in signatures)
        if d == 3:
            weighted = [f + [2*z for z in f] for f in table]
            assert not check(weighted, 4, 1)
            assert sum(weighted[0][:8])*3 == sum(weighted[0])
    print("three sharp dimensions, one biased common marginal, all next orders fail")


def all_maps():
    count = 0
    for colors in product(range(4), repeat=8):
        if len(set(colors)) < 4:
            continue
        # Equality at each singleton forces a half on each side since
        # pooling all classes gives the uniform distribution on the cube.
        if all(sum(2*((x >> i) & 1)-1 for x, c in enumerate(colors) if c == label) == 0
               for i in range(3) for label in range(4)):
            count += 1
            assert all(colors[x] == colors[7-x] for x in range(4))
    assert count == 24
    print(4**8, "maps of the 3-cube,", count, "onto with identical one-coordinate laws")


def weighted_checks():
    rng = Random(2324)
    cnt = 0
    for d in range(2, 8):
        for k in range(2, min(8, 1 << d)+1):
            for _ in range(4):
                labels = list(range(k))+[rng.randrange(k) for _ in range((1 << d)-k)]
                rng.shuffle(labels)
                f = [[rng.randrange(1, 8) if c == i else 0 for c in labels] for i in range(k)]
                common = 1
                for p in f:
                    common *= sum(p)
                f = [[x*(common//sum(p)) for x in p] for p in f]
                for q in range(d+1):
                    check(f, d, q)
                    cnt += 1
    print(cnt, "weighted spectral comparisons")


if __name__ == "__main__":
    examples()
    all_maps()
    weighted_checks()
