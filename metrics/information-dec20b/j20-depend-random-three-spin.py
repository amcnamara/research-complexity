"""Exact finite algebra for the random three-spin affinity bound."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from random import Random


def corner_table():
    count, sums = [0]*4, [0]*4
    for bits in product([-1, 1], repeat=9):
        z, x, y = bits[:3], bits[3:6], bits[6:]
        d = z.count(-1)
        c = 0
        for a, b in product([x, y], repeat=2):
            word = tuple((a if s == 1 else b)[i] for i, s in enumerate(z))
            c += prod(word)*(1+prod(z))//2
        if d == 0:
            assert c == 2*(prod(x)+prod(y))
        elif d == 2:
            i = z.index(1)
            j, k = (j for j in range(3) if j != i)
            assert c == (x[i]+y[i])*(x[j]*x[k]+y[j]*y[k])
        else:
            assert c == 0
        count[d] += 1
        sums[d] += c*c
    assert [Q(a, b) for a, b in zip(sums, count)] == [8, 0, 4, 0]
    assert Q(sum(sums), sum(count)) == Q(5, 2)
    return sum(count)


def gram_four(rows):
    return sum(sum(a*b for a, b in zip(x, y))**2 for x in rows for y in rows)


def test(n, seed):
    rng = Random(seed)
    words = list(product([-1, 1], repeat=n))
    count = len(words)
    edges = list(combinations(range(n), 3))
    gs = [rng.randint(-2, 2) for _ in edges]
    hs = [rng.randint(-2, 2) for _ in range(n)]
    js = [rng.randint(-2, 2) for _ in combinations(range(n), 2)]
    # Integer square roots of unnormalized masses, including hard limits.
    def scores(x):
        cubic = sum(t*x[i]*x[j]*x[k] for t, (i, j, k) in zip(gs, edges))
        pair = sum(h*a for h, a in zip(hs, x))
        pair += sum(t*a*b for t, (a, b) in zip(js, combinations(x, 2)))
        return cubic, pair

    vals = [scores(x) for x in words]
    lo = list(map(min, zip(*vals)))
    p = [1 << (a-lo[0]) for a, _ in vals]
    q = [1 << (b-lo[1]) for _, b in vals]
    if seed % 2:
        q = [a if x[0] == 1 and x[1] == x[2] else 0 for a, x in zip(q, words)]
    box_total = cross = null = 0
    for mask in range(count):
        z = tuple(-1 if mask & (1 << (n-1-i)) else 1 for i in range(n))
        assert 6*sum(z[i]*z[j]*z[k] for i, j, k in edges) == (
            sum(z)**3 - (3*n-2)*sum(z))
        rows = [i for i in range(count) if i & mask == 0]
        cols = [j for j in range(count) if j & mask == j]
        R = [[p[i+j]*p[(i+j)^mask] for j in cols] for i in rows]
        A = [[q[i+j]*q[(i+j)^mask] for j in cols] for i in rows]
        # All rows proportional, allowing the entire mask or a row to vanish.
        pivot = next((r for r in A if any(r)), None)
        if pivot is None:
            null += 1
        else:
            j = next(j for j, v in enumerate(pivot) if v)
            for r in A:
                assert all(u*pivot[j] == v*r[j] for u, v in zip(r, pivot))
        value = sum(a*b for r, t in zip(R, A) for a, b in zip(r, t))
        cost = sum(a*a for t in A for a in t)
        box = gram_four(R)
        assert box == gram_four(list(zip(*R)))
        assert value**4 <= cost**2 * box
        box_total += box
        cross += value
    inner = sum(a*b for a, b in zip(p, q))
    assert cross == inner**2
    assert inner**8 <= count*box_total*sum(b*b for b in q)**4
    return count, null


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Need assertions")
    print("corner assignments", corner_table())
    cases = [test(n, seed) for n in range(3, 8) for seed in range(6)]
    print("masks and null masks", *map(sum, zip(*cases)))
