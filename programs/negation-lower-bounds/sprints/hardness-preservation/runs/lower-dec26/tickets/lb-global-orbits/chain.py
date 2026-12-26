"""Construct and check the invariant score classes. No search over large graphs."""
from itertools import combinations, product
from math import comb
from random import Random


def parameters(v):
    n, k, h = comb(v, 2), (v + 1) // 2, v // 32
    return n, k, h, v - k, n // 64


def capacity(v):
    n, k, h, w, b = parameters(v)
    a = k - h - 2
    lower = comb(k, 2) + h*w + a + b
    upper = comb(k, 2) - 1 + (k-2)*(w-h) - b
    assert min(h, a-1) > 0 and a + 2*b <= a*(w-h)
    assert 3*lower <= n <= 3*upper//2, (v, n, lower, upper)


def graph(v, t, j, answer, seed):
    n, k, h, w, b = parameters(v)
    assert 0 <= j <= h*h
    assert (n+2)//3 <= t <= 2*n//3
    g = set(combinations(range(k), 2))
    if not answer:
        g.remove((h, h+1))
    remaining = j
    for i in range(h):
        extra = min(remaining, h)
        remaining -= extra
        g.update((i, k+s) for s in range(w-h+extra))
    assert remaining == 0
    g.update((i, k) for i in range(h, k-2))
    slots = list(product(range(h, k-2), range(k+1, v-h)))
    for i in range(b):
        g.add(slots[2*i + ((seed >> i) & 1)])
    need = t-len(g)
    assert 0 <= need <= len(slots)-2*b
    g.update(slots[2*b:2*b+need])
    assert len(g) == t
    return g


def observe(v, g):
    n, k, h, w, b = parameters(v)
    degree = [0]*v
    for x, y in g:
        degree[x] += 1
        degree[y] += 1
    eligible = {i for i in range(v) if degree[i] >= k-1}
    high = len(eligible) > k
    edges = sum(x in eligible and y in eligible for x, y in g)
    local = int(edges >= comb(k, 2))
    surplus = sum(max(0, d-(v-1-h)) for d in degree)
    return high, local, surplus


def realization():
    rng = Random(29487)
    total = 0
    for v in (64, 65, 96, 97, 128, 129):
        n, k, h, w, b = parameters(v)
        for t in ((n+2)//3, n//2, 2*n//3):
            for j, y in product(range(h*h+1), range(2)):
                previous = None
                for seed in (0, 1, 2**b-1):
                    g = graph(v, t, j, y, seed)
                    assert g != previous
                    previous = g
                    assert observe(v, g) == (False, y, j)
                    perm = list(range(v))
                    rng.shuffle(perm)
                    image = {tuple(sorted((perm[a], perm[b]))) for a, b in g}
                    assert observe(v, image) == (False, y, j)
                    total += 1
    return total


def small():
    words = 0
    for v in (4, 5, 6):
        n, k, *_ = parameters(v)
        edges = list(combinations(range(v), 2))
        cliques = [set(combinations(s, 2)) for s in combinations(range(v), k)]
        for mask in range(2**n):
            g = {e for i, e in enumerate(edges) if mask >> i & 1}
            high, local, _ = observe(v, g)
            assert high or local == any(c <= g for c in cliques)
            words += 1
    return words


def splices():
    checked = 0
    for q in range(5):
        k = 2**q
        for l in range(k+1):
            for j, r, high, easy, f in product(range(l+1), range(k),
                                                range(2), range(2), range(2)):
                if not high and easy != f:
                    continue
                actual = 2*(l+r if high else j)+f
                for d in range(2*(k+l)+1):
                    if d <= 2*l:
                        bit = high or 2*j+easy >= d
                    elif d == 2*l+1:
                        bit = (2*r+f >= 1) and (high or (j == l and easy))
                    else:
                        bit = high and 2*r+f >= d-2*l
                    assert bit == (actual >= d)
                    checked += 1
    return checked


if __name__ == '__main__':
    for vertices in range(64, 100001):
        capacity(vertices)
    print("orders", 100001-64)
    print("relabelled constructions", realization())
    print("small graphs", small())
    print("threshold cases", splices())
