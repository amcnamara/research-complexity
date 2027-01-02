"""Simultaneous free triples and shared matrices, using exact arithmetic."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'cc-design-bundle'))
from toggles import grid


def private_lines():
    pts, colors, star, lines = grid(4)
    centers = [pts.index(p) for p in ((0, 0, 0, 0), (1, 1, 2, 2), (2, 2, 1, 1))]
    free = [star[a][j] for j, a in enumerate(centers)]
    base = [int(c == 0) for c in colors]
    for a in centers:
        for _, _, c in star[a]:
            base[c] = 1
    hits = {}
    for values in product((0, 1), repeat=9):
        cut = base.copy()
        for v, a in zip((v for e in free for v in e), values):
            cut[v] = a
        cost = 0
        for j, e in lines:
            n = sum(cut[v] for v in e)
            if e not in free:
                assert n in (1, 2)
            cost += 3**j*(n-1)*(n-2)//2
        hits[values] = cost
    total = ties = 0
    for inside in product(range(3), repeat=3):
        for x in product((0, 1), repeat=3):
            for y in product(range(4), repeat=3):
                bits = []
                for i, a, b in zip(inside, x, y):
                    loc = [b//2, b % 2]
                    loc.insert(i, a)
                    bits.extend(loc)
                cost = hits[tuple(bits)]
                assert cost == sum(3**j for j in range(3) if y[j] == 3*x[j])
                total += 1
                ties += cost == 0
    return total, ties


def robust(n):
    words = list(product(range(4), repeat=n))
    patterns = list(product(range(2), repeat=n))
    neutral = (1,)*n
    masks = [(1, 2, 3), (0, 1, 2)]
    menus = {x: list(product(*(masks[b] for b in x))) for x in patterns}
    records = {}

    def add(key, f):
        h = {y: f(y) for y in words}
        assert min(h.values()) >= 0
        beta = []
        for i in range(n):
            def val(b):
                return h[neutral[:i]+(b,)+neutral[i+1:]]
            beta.append(val(0)+val(3)-val(1)-val(2))
        avg = {x: Q(sum(h[y] for y in menu), 3**n) for x, menu in menus.items()}
        best = min(patterns, key=avg.get)
        for x in patterns:
            error = 60*n*n*avg[x]
            for y in words:
                approx = sum(c for c, u, v in zip(beta, x, y) if v == 3*u)
                assert abs(h[y]-approx) <= error
            for i in range(n):
                if best[i] != x[i]:
                    assert abs(beta[i]) <= 2*error
        records[key] = h, beta, avg, best

    for seed in range(5):
        a = tuple((j+2)*(seed+1) % 11 - 5 for j in range(2*n))
        def noise(y):
            return (seed+sum(a[2*i]*(b//2)+a[2*i+1]*(b % 2)
                             for i, b in enumerate(y)))**2
        add(('dense', seed), noise)
    # Blocks of two positions. Each block uses one common matrix throughout.
    for pos in range(0, n, 2):
        for a, b in product(range(2), repeat=2):
            add((pos, a, b), lambda y: 3**pos*((y[pos] == 3*a)+3*(y[pos+1] == 3*b)))
        assert len({tuple(records[pos, a, b][1]) for a, b in product(range(2), repeat=2)}) == 1
    for x in patterns:
        parts = [(j, x[j], x[j+1]) for j in range(0, n, 2)]
        for y in words:
            assert sum(records[j][0][y] for j in parts) == sum(
                3**i for i in range(n) if y[i] == 3*x[i])
        weighted = [(j, 1) for j in parts]+[(('dense', j), Q(1, 2**40)) for j in range(5)]
        mu = sum(w*records[j][2][x] for j, w in weighted)
        assert 4*60*n*n*mu < Q(1, 4)
        for i in range(n):
            vote = sum(w*records[j][1][i]*(2*records[j][3][i]-1) for j, w in weighted)
            assert (2*x[i]-1)*vote > 0
    return len(records)*len(patterns)*len(words), len(patterns)*n


if __name__ == '__main__':
    print('all outside patterns, ties', *private_lines())
    print('interpolation checks, predictions', *robust(4))
