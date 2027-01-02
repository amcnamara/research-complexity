"""Finite arithmetic checks for the simultaneous bit comparisons. Standard library only."""
from itertools import combinations, product
from random import Random


def repairs():
    r = 4
    labels = range(3*r)
    masks = [frozenset(a) for a in combinations(labels, r)]
    edges = list(combinations(labels, 2))
    incidence = {a: {i for i, (p, q) in enumerate(edges) if p in a and q in a}
                 for a in masks}
    data = [frozenset(i for i in range(r) if (v >> i) & 1) for v in range(2**r)]
    columns = [u | frozenset(range(2*r, 3*r-len(u))) for u in data]
    rng = Random(171)
    count = 0
    K = 1 << (r+4)
    for u in data:
        s = u | frozenset(range(r, 2*r-len(u)))
        assert len(s) == r
        a, b = sorted(s)[:2]
        tight = [A for A in masks if len(A & s) in (1, 2)]
        V = [K*sum(i in incidence[A] for A in tight) for i in range(len(edges))]
        for D in columns:
            if D & s:
                continue
            f, h = sorted(D)[:2]
            d1, d2 = (D-{f}) | {a}, (D-{h}) | {b}
            d12 = (D-{f, h}) | {a, b}
            change = [int(i in incidence[D]) + int(i in incidence[d12])
                      - int(i in incidence[d1]) - int(i in incidence[d2])
                      for i in range(len(edges))]
            assert sum(abs(x) for x in change) == 4
            assert sum(change[i] for i in incidence[s]) == 1
            fill = sum(rng.randrange(2) << i for i in range(1, r+3))
            p = [v + fill + (x < 0) for v, x in zip(V, change)]
            q = [fill + (x > 0) for x in change]
            for A in columns:
                if len(s & A) != 1:
                    continue
                for levels in [(i,) for i in range(1, r+3)] + [(1, 2)]:
                    P, Q = p[:], q[:]
                    for i in levels:
                        for e in incidence[A] ^ incidence[D]:
                            assert ((P[e] ^ Q[e]) >> i) & 1 == 0
                            if ((P[e] >> i) & 1) ^ (e in incidence[D]):
                                P[e] ^= 1 << i
                            else:
                                Q[e] ^= 1 << i
                    step = sum(1 << i for i in levels)
                    assert 1 <= step < K
                    assert A in tight and d12 in tight and D not in tight
                    for e in range(len(V)):
                        assert P[e]-Q[e] == V[e]-change[e] + step*(
                            (e in incidence[D])-(e in incidence[A]))
                    count += 1
    return count


def discounts():
    rng = Random(6126)
    n = 0
    for _ in range(250):
        p, q = [[rng.randint(-50, 50) for _ in range(4)] for _ in range(2)]
        weight = sum(abs(a+b) for a, b in zip(p, q))
        assert 2*max(sum(max(0, t*(a+b)) for a, b in zip(p, q))
                     for t in (-1, 1)) >= weight
        for move in product((-1, 0, 1), repeat=len(p)):
            for t in (-1, 1):
                price = sum((a-b)*x for a, b, x in zip(p, q, move))
                actual = sum(a*(t+x)+b*(t-x) for a, b, x in zip(p, q, move) if x)
                assert abs(actual-price) <= weight
                n += 1
    return n


def prefixes():
    rng = Random(608)
    trials = 0
    for m in range(1, 9):
        for _ in range(20):
            order = list(range(2**m))
            rng.shuffle(order)
            block = 1 << (m//2)
            whole = [0]*(len(order)//block)
            partial = total = 0
            for x in order:
                j = next((i for i, y in enumerate(order) if (x & y).bit_count() == 1),
                         len(order))
                for i, y in enumerate(order[:j]):
                    if x & y:
                        continue
                    total += 1
                    if i//block == j//block:
                        partial += 1
                    else:
                        whole[i//block] += 1
            assert max(whole) <= 2**m and partial <= block*2**m
            assert total == sum(whole)+partial
            trials += 1
    return trials


if __name__ == "__main__":
    print("repairs", repairs(), "flip prices", discounts(), "orders", prefixes())
