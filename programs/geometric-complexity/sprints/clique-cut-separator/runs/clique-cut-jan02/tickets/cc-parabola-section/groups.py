"""Rational checks of the coefficient section around weighted sums of tight triples."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

def pairs(n):
    return combinations(range(n), 2)


def literal(indices, signs):
    # 8 g(sum (1 + s_i X_i)/2), in constant, singleton and unordered pairs.
    r = len(indices)
    out = {(): r*r - 5*r + 8}
    out.update({(i,): 2*(r-3)*s for i, s in zip(indices, signs)})
    for i, j in pairs(r):
        out[tuple(sorted((indices[i], indices[j])))] = 2*signs[i]*signs[j]
    return out


def plus(p, q, weight=1):
    y = p.copy()
    for I, x in q.items():
        y[I] = y.get(I, 0) + weight*x
    return y


def norm(p):
    return sum(map(abs, p.values()))


def read(p, x):
    s = 0
    for I, v in p.items():
        for i in I:
            v *= x[i]
        s += v
    return s


def canonical(n, tags, weights):
    deg = [sum(x for e, x in weights.items() if i in e) for i in range(n)]
    p = {(): (n-2)*sum(weights.values())}
    for i, j in pairs(n):
        p[i, j] = tags[i]*tags[j]*((n-4)*weights.get((i, j), 0)+deg[i]+deg[j])
    return p


def reindex(p, roots, signs):
    order = sorted(set(roots))
    result = {}
    for I, value in p.items():
        dest = []
        for i in I:
            dest.append(order.index(roots[i]))
            value *= signs[i]
        key = () if len(dest) == 2 and dest[0] == dest[1] else tuple(sorted(dest))
        result[key] = result.get(key, 0) + value
    return result


def recover(n, p, gamma, rounds):
    c = p[()]
    if c == 0:
        assert norm(p) == 0
        return [], [], {}
    assert norm(p) <= n*n*c
    absvec = {e: abs(p.get(e, 0)) for e in pairs(n)}
    degrees = [(sum(a for e, a in absvec.items() if i in e)-2*F(c, n-2))/(2*n-6)
               for i in range(n)]
    weights = {}
    for (i, j), a in absvec.items():
        w = (a-degrees[i]-degrees[j])/(n-4)
        if w >= gamma*c/2:
            weights[i, j] = w
        else:
            assert w <= gamma*c/4
    start = min(i for i, _ in weights)
    tags = [1 if i == start or p.get(tuple(sorted((start, i))), 0) >= 0 else -1
            for i in range(n)]
    assert all(absvec[tuple(sorted((start, i)))] >= gamma*c/2
               for i in range(n) if i != start)
    baseline = canonical(n, tags, weights)
    assert norm(plus(p, baseline, -1)) <= gamma*c
    roots = list(range(n))
    parity = [1]*n
    for _ in range(rounds):
        r, s = roots.copy(), parity.copy()
        for (i, j) in weights:
            for a, b in ((i, j), (j, i)):
                if roots[b] < r[a]:
                    r[a], s[a] = roots[b], -parity[b]
        roots, parity = r, s
    assert all(roots[i] == roots[j] and parity[i] == -parity[j] for i, j in weights)
    assert len({roots[i] for i, _ in weights}) >= 2
    signs = [a*tags[i]*tags[r] for i, (a, r) in enumerate(zip(parity, roots))]
    return roots, signs, reindex(p, roots, signs)


def check():
    rng = Random(1087)
    totals = dict(anchors=0, readings=0, off=0, tied=0, strict=0, controls=0)
    graphs = [
        (6, [(0, 1), (2, 3), (4, 5)]),
        (8, [(0, 2), (0, 3), (1, 2), (1, 3), (4, 5), (4, 6)]),
        (9, [(0, 1), (1, 2), (2, 3), (3, 4), (5, 6)]),
    ]
    for n, edges in graphs:
        gamma = F(1, 10*n*n)
        assert recover(n, {(): 0}, gamma, 4) == ([], [], {})
        for trial in range(8):
            labels = list(range(n))
            rng.shuffle(labels)
            tags = [rng.choice([-1, 1]) for _ in labels]
            weights = {tuple(sorted((labels[i], labels[j]))):
                       (rng.randint(1, 9) if trial else 1) for i, j in edges}
            a = canonical(n, tags, weights)
            atoms = {}
            for (i, j), w in weights.items():
                for k in range(n):
                    if k not in (i, j):
                        atoms = plus(atoms, literal((i, j, k), (tags[i], tags[j], tags[k])),
                                     F(w, 2))
            assert norm(plus(a, atoms, -1)) == 0
            totals["anchors"] += 1
            for length in range(n+1):
                v = literal(rng.sample(labels, length), [rng.choice([-1, 1]) for _ in range(length)])
                p = plus(a, v, gamma*a[()]/(128*norm(v)))
                roots, signs, q = recover(n, p, gamma, 4)
                order = sorted(set(roots))
                totals["readings"] += 1
                for x in product((-1, 1), repeat=n):
                    y = read(p, x)
                    if any(x[i]*tags[i] == x[j]*tags[j] for i, j in weights):
                        assert y >= gamma*p[()]
                        totals["off"] += 1
                    else:
                        assert all(x[i] == signs[i]*x[roots[i]] for i in range(n))
                        assert y == read(q, [x[r] for r in order]) >= 0
                        totals["strict" if y > 0 else "tied"] += 1
    # Coincident signed-triple descriptions of the same oriented pair loss.
    for i, j in pairs(6):
        for s in (-1, 1):
            descriptions = []
            for k in range(6):
                if k not in (i, j):
                    descriptions.append(plus(literal([i,j,k], [1,s,1]),
                                             literal([i,j,k], [1,s,-1])))
            for v in descriptions:
                assert norm(plus(v, {(): 4, (i,j): 4*s}, -1)) == 0
    # Two controls with size-two masks on six labels, all modes and data words.
    for pair in pairs(6):
        v = literal((*pair, 6, 7), (1, 1, 1, 1))
        for x in product((0, 1), repeat=8):
            h = sum(x[i] for i in pair)
            s, t = x[6], 1-x[7]
            assert read(v, [2*b-1 for b in x]) == 8*(t*(1-s)+(s-t)*h+h*(h-1)//2)
            totals["controls"] += 1
    return totals


if __name__ == "__main__":
    print(check())
