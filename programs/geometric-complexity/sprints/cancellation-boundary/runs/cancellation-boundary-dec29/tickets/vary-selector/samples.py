"""Tests of exposed triples, contamination and fixed copies in a matching cube."""
from itertools import combinations, product
from math import comb
from random import Random


def triangle(points):
    base, first, second = points
    m = len(base)
    positions = {key: [] for key in product((0, 1), repeat=2)}
    for i, bit in enumerate(base):
        positions[first[i] ^ bit, second[i] ^ bit].append(i)
    a, b, c = [positions[j] for j in ((1, 0), (0, 1), (1, 1))]
    assert sum(bool(t) for t in (a,b,c)) >= 2

    def deficit(word):
        z = [x ^ y for x,y in zip(base,word)]
        amount = sum(z[i] for i in positions[0, 0])
        for group in (a,b,c):
            if group:
                amount += sum((z[i]-z[group[0]])**2 for i in group[1:])
        if a and b and c:
            amount += (z[c[0]]-z[a[0]]-z[b[0]])**2
        elif not c:
            amount += z[a[0]]*z[b[0]]
        elif not b:
            amount += z[a[0]]*(1-z[c[0]])
        else:
            amount += z[b[0]]*(1-z[c[0]])
        return amount
    return deficit


def gaps():
    total = 0
    for m in range(2, 6):
        words = list(product((0, 1), repeat=m))
        for chosen in combinations(words, 3):
            d = triangle(chosen)
            assert [x for x in words if d(x) == 0] == list(chosen)
            # Every term is a quadratic. Recover the exact affine function.
            bias = d(words[0])
            def value(*indices):
                return d(tuple(int(i in indices) for i in range(m)))
            u = [value(i)-bias for i in range(m)]
            v = {(i,j): value(i,j)-bias-u[i]-u[j] for i,j in combinations(range(m), 2)}
            assert sum(map(abs,u))+sum(map(abs,v.values())) <= 16*(m+1)
            assert all(d(x) == bias+sum(t*r for t,r in zip(x,u))+
                       sum(x[i]*x[j]*w for (i,j),w in v.items()) for x in words)
            total += 1
    print(total, "triangles exposed with integer margin and coefficient check")


def witness():
    # Sample one designated source per target point. All other samples
    # project to convex combinations, which need not be vertices.
    rng = Random(5812)
    m, k = 10, 2
    N, q = 2**m, 2**k
    words = list(product((0,1),repeat=m))
    chosen = isolated = 0
    for _ in range(4096):
        draws = [[rng.randrange(N*q) for _ in range(q)] for _ in range(3)]
        hits = [[i for i in group if i < N] for group in draws]
        if not all(len(group) == 1 for group in hits):
            continue
        chosen += 1
        corners = [words[group[0]] for group in hits]
        if len(set(corners)) != 3:
            continue
        gap = triangle(corners)
        # Fixed fractional outputs attached to all nonrepresentatives.
        if all(3*gap(words[i % N])+gap(words[(i//3) % N]) >= 2
               for group in draws for i in group if i >= N):
            isolated += 1
    assert isolated > 4096//128
    print(chosen, "triples sampled once per list,", isolated, "isolated by margin")


def controls():
    count = 0
    for n in range(2, 12):
        for k in range(n-1):
            m = n-k
            if n >= 2*(k+1):
                # Positions of disjoint designated matching segments.
                edges = [(2*i, 2*i+1) for i in range(k+1)]
            else:
                edges = list(combinations(range(n), 2))
            for keep in combinations(range(n), m):
                assert any(i in keep and j in keep for i,j in edges)
                count += 1
            assert len(edges) >= k+1
    assert count == sum(comb(n,k) for n in range(2,12) for k in range(n-1))
    print(count, "surviving coordinate sets in the matching control")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    gaps()
    witness()
    controls()
