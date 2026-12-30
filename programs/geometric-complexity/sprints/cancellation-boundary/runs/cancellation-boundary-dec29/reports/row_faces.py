"""Exact checks of the exposed row copies. No optimization or external packages."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random

rng = Random(319)


def instance(n):
    edges = list(combinations(range(n+1), 2))
    q = len(edges)
    k = 2*(n+1)*(n-1)+2*q
    m = 4*((k+3)//4)
    rows = list(range(9*m//2))
    rng.shuffle(rows)
    ports = {i: rows[3*i:3*i+3] for i in range(m)}
    owner = {a: i for i in ports for a in ports[i]}
    # Worst case. Each external row removes a different active label.
    ext = [ports[i][0] for i in range(2*q)]
    fallback = {a: owner[a] if i % 2 else rng.randrange(m)
                for i, a in enumerate(ext)}
    groups = dict(enumerate([list(range(2*q+i*2*(n-1), 2*q+(i+1)*2*(n-1)))
                             for i in range(n+1)]))
    assert groups[n][-1] == k-1
    pool, paths = {}, []
    for i, group in groups.items():
        pool[i] = [ports[j][2] for j in group] + [ports[group[0]][0], ports[group[-1]][1]]
        rng.shuffle(pool[i])
        paths.extend((ports[j][1], ports[l][0], i) for j, l in zip(group, group[1:]))
    links = [(pool[i].pop(), pool[j].pop(), pool[i].pop(), pool[j].pop())
             for i, j in edges]
    assert not any(pool.values())
    contrasts = []
    for a, b in zip(ext[::2], ext[1::2]):
        contrasts.append(Counter({('e', a, b): 1, ('y', a, fallback[a]): -1,
                                  ('y', b, fallback[b]): -1}))

    def record(x, switches):
        v = Counter()
        used = set()
        def take(a, b=None, label=None):
            assert a not in used
            used.add(a)
            if b is not None:
                assert b not in used
                used.add(b)
                v['e', a, b] = 1
            else:
                v['y', a, owner[a] if label is None else label] = 1

        def link(a, b, bit):
            if bit:
                take(a)
                take(b)
            else:
                take(a, b)

        for i in groups:
            if x[i]:
                for j in groups[i]:
                    v['x', j] = 1
        for a, b, i in paths:
            link(a, b, x[i])
        for l, (i, j) in enumerate(edges):
            r, t, p, z = links[l]
            link(r, t, x[j])
            a, b = ext[2*l:2*l+2]
            for u, w, h in [(p, a, i), (z, b, j)]:
                take(u, None if x[h] else w)
            if switches[l] and x[i] and x[j]:
                take(a, b)
            else:
                for w, h in [(a, i), (b, j)]:
                    if x[h]:
                        take(w, label=fallback[w])
        for a in rows:
            if a not in used:
                take(a, label=0)
        assert used == set(rows)
        for a, j in owner.items():
            if a in ports[j][:2] or j < k:
                if v['x', j] and v['y', a, j]:
                    v['z', a] = 1
        for (i, j), (r, *_) in zip(edges, links):
            assert v['z', r] == x[i]*x[j]
        return v

    zero = (0,)*q
    base = record((1,)+(0,)*n, zero)
    coeff = []
    for i, j in edges:
        c = record(tuple(int(h in {0, i, j}) for h in range(n+1)), zero)
        c.subtract(base)
        if i:
            c.subtract(coeff[i-1])
            c.subtract(coeff[j-1])
        coeff.append(c)
    switches = (list(product(range(2), repeat=q)) if n == 3 else
                [tuple(rng.randrange(2) for _ in edges) for _ in range(12)])
    for bits in product(range(2), repeat=n):
        x = (1,)+bits
        for switch in switches:
            pred = base.copy()
            for l, (i, j) in enumerate(edges):
                if x[i] and x[j]:
                    pred.update(coeff[l])
                    if switch[l]:
                        pred.update(contrasts[l])
            assert pred == record(x, switch)
    return (2**n)*len(switches)


def determinant(a):
    n = len(a)
    total = 0
    for p in permutations(range(n)):
        term = (-1)**sum(p[i] > p[j] for i, j in combinations(range(n), 2))
        for i, j in enumerate(p):
            term *= a[i][j]
        total += term
    return total


def check_switches():
    for n in range(1, 7):
        for _ in range(7):
            c = [[rng.randrange(-3, 4) for _ in range(n)] for _ in range(n)]
            v = [[rng.randrange(-2, 3) for _ in range(n)] for _ in range(n)]
            total = 0
            for x in product(range(2), repeat=n):
                a = [[c[i][j]+x[j]*v[i][j] for j in range(n)] for i in range(n)]
                total += (-1)**(n-sum(x))*determinant(a)
            assert total == determinant(v)


if __name__ == "__main__":
    for a, b, on in product(range(2), repeat=3):
        scores = [(pair-a*b if on else -pair, pair) for pair in range(1+a*b)]
        assert [r for r in scores if r[0] >= 0] == [(0, on*a*b)]
    check_switches()
    print("Local cases 8, determinant identities 42, complete records",
          sum(instance(n) for n in (3, 4, 5, 6)))
