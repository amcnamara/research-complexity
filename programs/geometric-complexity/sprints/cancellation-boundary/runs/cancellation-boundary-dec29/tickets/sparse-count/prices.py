"""Fixed finite test of the sparse exposure and its threshold ties."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial
from random import Random

from mask import placements

STATES = ((0, 1, 0), (0, 0, 0), (1, 0, 0), (0, 0, 1), (1, 0, 1))
U = ('sum',)


def record(bits, links, states):
    n = len(bits)
    a = {('x', i): x for i, x in enumerate(bits)}
    for (u, v, _), (l, pair, r) in zip(links, states, strict=True):
        a['y', u], a['e', u], a['y', v] = l, pair, r
    for i in range(3*n):
        if i % 3 != 2:
            a['z', i] = a['y', i]*bits[i//3]
    a[U] = sum(a['y', 3*i+2]*x for i, x in enumerate(bits))
    for row in range(3*n, 9*n//2):
        a['y', row] = 1
    assert len(a) == 9*n+1
    return a


def primary(groups, links):
    size = sum(map(len, groups))
    c = Counter({('y', i): 1 for i in range(9*size//2)})
    c[U] = 2
    for u, v, edge in links:
        c['e', u] = 2
        for i in (u, v) if edge is None else (u,):
            c['x', i//3] -= 1
            c['y', i] -= 1
            if i % 3 != 2:
                c['z', i] = 2
    return c


def probes(plan, orders):
    groups, links = plan
    t, m = len(orders), len(orders[0])
    n = t+m
    p = m**2+1
    c = Counter({k: (p+1)*v for k, v in primary(*plan).items()})
    for i, g in enumerate(groups):
        c['x', g[0]] += p if i < t else 1
    for u, v, edge in links:
        if edge is None:
            continue
        i, j = edge
        if j < t:
            cost = -2*p
        elif i < t:
            cost = -(2*orders[i].index(j-t)+1)
        else:
            cost = 2
        c['z', v] += cost
    assert len(groups) == n
    assert max(map(abs, c.values())) <= 3*(p+1)
    return c, (p+1)*(9*sum(map(len, groups))//2)+p


def dot(c, a):
    return sum(v*a[k] for k, v in c.items())


def chart(plan, x):
    groups, links = plan
    bits = tuple(value for g, value in zip(groups, x, strict=True) for _ in g)
    states = tuple((f, 1-f, f) for f in (bits[u//3] for u, v, _ in links))
    a = record(bits, links, states)
    assert dot(primary(*plan), a) == 9*len(bits)//2
    assert a[U] == sum(bits)
    for u, v, edge in links:
        if edge is not None:
            i, j = edge
            assert a['z', v] == x[i]*x[j]
    return a


def expect(orders, x):
    t, m = len(orders), len(orders[0])
    p = m*m+1
    picked = {j for j in range(m) if x[t+j]}
    used = {i for i in range(t) if x[i]}
    cost = sum(2*order.index(j)+1 for i, order in enumerate(orders)
               if i in used for j in picked)
    gain = len(picked)**2-cost-p*(len(used)-1)**2+p
    winner = len(used) == 1 and set(orders[next(iter(used))][:len(picked)]) == picked
    assert gain <= p and (gain == p) == winner
    return gain, winner


def exhaustive():
    plan = placements(4)
    t = m = 2
    p = 5
    orders = list(product(permutations(range(m)), repeat=t))
    prices = [probes(plan, order) for order in orders]
    winners = [set() for _ in orders]
    failed = [0]*len(orders)
    s = 18
    # The six spare flags each strictly increase every tested objective.
    # Check all 250000 joint states of the other coordinates.
    base = primary(*plan)
    assert all(c['y', i] == p+1 for c, h in prices for i in range(12, 18))
    total = 0
    for x in product((0, 1), repeat=4):
        for states in product(STATES, repeat=6):
            a = record(x, plan[1], states)
            gap = s-dot(base, a)
            assert gap >= 0
            key = tuple(a.values())
            for i, (c, h) in enumerate(prices):
                shortfall = h-dot(c, a)
                assert shortfall >= gap
                failed[i] += int(0 < gap == shortfall)
                if shortfall == 0:
                    winners[i].add(key)
            total += 1
    for i, order in enumerate(orders):
        actual = {tuple(chart(plan, x).values()) for x in product((0, 1), repeat=4)
                  if expect(order, x)[1]}
        assert actual == winners[i] and len(actual) == t*(m+1)
        assert failed[i] > 0
    print("joint states, normals, false ties at smaller multiplier", total, len(orders), failed)


def bigger(n, t):
    rng = Random(100*n+t)
    m = n-t
    plan = placements(n)
    base = primary(*plan)
    size = sum(map(len, plan[0]))
    prefix = {x: chart(plan, x) for x in product((0, 1), repeat=n)}
    all_lists = factorial(m)**t <= 600
    orders = (list(product(permutations(range(m)), repeat=t)) if all_lists else
              [tuple(tuple(rng.sample(range(m), m)) for _ in range(t)) for _ in range(20)])
    faces = set()
    for order in orders:
        c, h = probes(plan, order)
        p = m*m+1
        face = set()
        for x, a in prefix.items():
            score, wins = expect(order, x)
            assert dot(c, a)-h == score-p
            if wins:
                face.add(x)
        assert len(face) == t*(m+1)
        faces.add(frozenset(face))
        # Corrupt the pair between the first two selectors, preserving both bits.
        a = dict(prefix[(1, 1)+(0,)*(n-2)])
        (u, v), = [(u, v) for u, v, e in plan[1] if e == (0, 1)]
        a['e', u] = 1
        for r in (u, v):
            assert a['y', r] == 1
            a['y', r] = 0
            if r % 3 == 2:
                a[U] -= 1
            else:
                a['z', r] = 0
        assert 9*size//2-dot(base, a) == 1 and h-dot(c, a) == 1
        for _ in range(4):
            a = record([rng.randrange(2) for _ in range(size)], plan[1],
                       [rng.choice(STATES) for _ in plan[1]])
            assert h-dot(c, a) >= 9*size//2-dot(base, a)
    if all_lists:
        assert len(faces) == factorial(m)**t
    print("n t N, probes, distinct winner sets", n, t, size, len(orders), len(faces))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    exhaustive()
    for n, t in ((5, 2), (6, 3), (6, 2), (7, 3), (8, 4), (9, 4)):
        bigger(n, t)
