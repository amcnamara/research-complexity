"""Rational replay of the common observation fiber in fiber.md."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations


def g(j):
    return (j-1)*(j-2)//2


def all_subsets(items):
    return [frozenset(t) for n in range(len(items)+1) for t in combinations(items, n)]


def affine_data(block):
    # Rational expansion of each remaining row on an affine basis.
    basis, reductions, reps = [], [], {}
    for u, row in block.items():
        residual = [F(1), *map(F, row)]
        coeff = defaultdict(F)
        for j, normalized, weight in reductions:
            c = residual[j]
            residual = [x-c*y for x, y in zip(residual, normalized, strict=True)]
            for b, h in weight.items():
                coeff[b] += c*h
        if any(residual):
            j = next(i for i, x in enumerate(residual) if x)
            den = residual[j]
            weight = {b: -h/den for b, h in coeff.items()}
            weight[u] = F(1)/den
            reductions.append((j, [v/den for v in residual], weight))
            basis.append(u)
            reps[u] = {u: F(1)}
        else:
            reps[u] = coeff
    return set(basis), reps


def fixture(r, d, W, counts):
    k, p = len(W), len(W[0])
    assert k == 3*r and 2*d+3+2*(p+1) <= k
    first, U = affine_data(dict(enumerate(W)))
    second, V = affine_data({u: w for u, w in enumerate(W) if u not in first})
    rest = sorted(set(range(k))-first-second)
    pins, free, dummy = rest[:3], rest[3:3+d], rest[3+d:3+2*d]
    zeros = set(range(k))-set(pins)-set(free)
    base = frozenset(dummy + sorted(zeros-set(dummy))[:r-d])
    one, two = pins[:2]
    counts[0] += 1

    def observation(a):
        sums = [sum(W[i][j] for i in a) for j in range(p)]
        assert len(a) == r
        return [1, *(int(i in a) for i in range(k)),
                *(v*int(i in a) for i in range(k) for v in sums)]

    def exchange(pair, other):
        # Signed tight-mask representation of the projected exchange.
        result = defaultdict(F)

        def vector(edge, reps):
            u, v = edge
            if reps is None:
                return {u: F(1), v: F(-1)}
            return {b: reps[u].get(b, 0)-reps[v].get(b, 0)
                    for b in set(reps[u]) | set(reps[v])}

        def add(a, b, sign):
            assert not set(a) & set(b)
            pin = next(x for x in pins if x not in a and x not in b)
            # Decompose the two zero-sum vectors into elementary swaps.
            for i, ci in a.items():
                for j, cj in b.items():
                    i0, j0 = next(iter(a)), next(iter(b))
                    if not ci*cj or i == i0 or j == j0:
                        continue
                    context = sorted(zeros-{i, i0, j, j0})[:r-3]+[pin]
                    for x, dx in ((i, 1), (i0, -1)):
                        for y, dy in ((j, 1), (j0, -1)):
                            result[frozenset(context+[x, y])] += sign*ci*cj*dx*dy
        add(vector(pair, U), vector(other, None), 1)
        add(vector(pair, None), vector(other, V), 1)
        add(vector(pair, U), vector(other, V), -1)
        counts[1] += 1
        return result

    def move(a, i, j):
        return (a-{i}) | {j}

    masks = all_subsets(list(range(d)))
    rep = {}
    for subset in masks:
        q = defaultdict(F)
        a = move(base, dummy[0], one)
        b = move(base, dummy[1], two)
        q[a] += 1
        q[b] += 1
        q[move(a, dummy[1], two)] -= 1
        q.update({key: q[key]+c for key, c in
                  exchange((one, dummy[0]), (two, dummy[1])).items()})
        child = base
        for i in sorted(subset):
            other = dummy[(i+1) % d]
            anchor = move(base, other, one)
            q[move(anchor, dummy[i], free[i])] += 1
            q[anchor] -= 1
            for key, v in exchange((free[i], dummy[i]), (one, other)).items():
                q[key] -= v
            child = move(child, dummy[i], free[i])
        for i, j in combinations(sorted(subset), 2):
            for key, v in exchange((free[i], dummy[i]), (free[j], dummy[j])).items():
                q[key] += v
        rep[subset] = child, {a: c for a, c in q.items() if c}
    tight = set().union(*(set(q) for _, q in rep.values()))
    words = {x: frozenset(pins+[free[j] for j in x]) for x in masks}
    assert all(g(len(w & a)) == 0 for w in words.values() for a in tight)
    counts[2] += len(tight)
    norm = max(abs(c) for _, q in rep.values() for c in q.values())
    step = F(1, len(tight))/(1+norm)

    def obs(prob):
        out = [F(0)]*(1+k+k*p)
        for a, w in prob.items():
            for i, t in enumerate(observation(a)):
                out[i] += w*t
        return out

    mu = {a: F(1, len(tight)) for a in tight}
    anchor = obs(mu)
    for subset, (child, q) in rep.items():
        assert obs(q) == observation(child)
        prob = {a: w-step*q.get(a, 0) for a, w in mu.items()}
        prob[child] = prob.get(child, 0)+step
        assert min(prob.values()) >= 0 and sum(prob.values()) == 1
        assert obs(prob) == anchor
        counts[3] += 1
        for x, w in words.items():
            assert sum(c*g(len(w & a)) for a, c in prob.items()) == step*g(len(x & subset))
            counts[4] += 1


if __name__ == "__main__":
    counts = [0]*5
    for r, p in ((5, 0), (6, 1), (7, 2), (8, 3), (8, 5)):
        d = min(r, (3*r-2*p-5)//2, 5)
        fixture(r, d, [[(i+1)**j for j in range(1, p+1)] for i in range(3*r)], counts)
        fixture(r, d, [[int(i == j) for j in range(p)] for i in range(3*r)], counts)
    print("fixtures, exchanges, tight masks, common observations, entries", *counts)
