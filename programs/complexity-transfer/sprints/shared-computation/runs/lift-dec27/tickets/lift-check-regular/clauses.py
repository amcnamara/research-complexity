"""Occurrence permutations, endpoint arithmetic and the universal clause decoder."""
from collections import Counter
from itertools import permutations, product
from math import isqrt
from random import Random


def link(u, v, t, a, b, c, d):
    return ((-u, v, -t), (t, a, -b), (a, b, -c), (b, c, -d),
            (b, c, d), (t, -a, -d), (t, -a, d))


def holds(clause, bits):
    return any(bits[abs(lit)-1] == (lit > 0) for lit in clause)


def local():
    rules = link(1, 2, 3, 4, 5, 6, 7)
    possible = set()
    for bits in product((0, 1), repeat=7):
        if all(holds(c, bits) for c in rules):
            assert bits[2] and bits[0] <= bits[1]
            possible.add(bits[:2])
    assert possible == {(0, 0), (0, 1), (1, 1)}
    assert not holds(rules[0], (1, 0, 1, 1, 1, 1, 1))
    assignments = set(permutations((0, 0, 1, 1, 2, 2, 3, 3)))
    assert len(assignments) == 2520
    for order in assignments:
        for address, left, right in product((0, 1), repeat=3):
            rows = (address,) * 4
            tables = ((left, right),) * 4
            assert all(tables[g][rows[g]] == (left, right)[address] for g in order)
    print("128 private and endpoint assignments, 2520 labelled occurrence pairings")


def instance(q, pad, seed):
    rnd = Random(seed)
    # At an incoming port, name the matching edge by its preimage.
    def star(x, y, p):
        j = p % 4
        if p >= 4:
            if j < 2:
                src = ((x - 2*y - j) % q, y)
            else:
                src = (x, (y - 2*x - (j % 2)) % q)
        else:
            src = (x, y)
        return [(x, y, (p-1) % 8), (x, y, p), (*src, 8+j)]

    edges = list(product(range(q), range(q), range(12)))
    rnd.shuffle(edges)
    idx = {e: i for i, e in enumerate(edges)}
    n = len(edges)
    order = {e: rnd.sample(range(8), 8) for e in edges}
    clauses, images, counts = set(), set(), Counter()

    def add(clause, expected=None):
        assert len({abs(i) for i in clause}) == 3
        key = frozenset(clause)
        assert key not in clauses
        clauses.add(key)
        counts.update(map(abs, key))
        # Pull back signed literals symbolically for every source word.
        literals = {((abs(i)-1)//4+1)*(1 if i > 0 else -1)
                    for i in clause if abs(i) <= 4*n}
        if expected is None:
            assert any(i > 4*n for i in clause) or any(-i in literals for i in literals)
        else:
            assert literals == expected and len(literals) == 3
            images.add(frozenset(literals))

    seen_stars = set()
    for x, y, p in product(range(q), range(q), range(8)):
        st = star(x, y, p)
        seen_stars.add(frozenset(st))
        for vals in product((0, 1), repeat=3):
            if sum(vals) % 2 == (x == y == p == 0):
                continue
            add([(4*idx[e]+order[e].pop()//2+1)*(1-2*b) for e, b in zip(st, vals)],
                {(idx[e]+1)*(1-2*b) for e, b in zip(st, vals)})
    assert not any(order.values()) and len(seen_stars) == 8*q*q
    assert len(images) == 32*q*q

    fillers = []
    for i in range(4*n):
        t = 4*n+5*i+1
        nxt = 4*(i//4)+(i+1)%4+1
        for clause in link(i+1, nxt, *range(t, t+5)):
            add(clause)
        fillers.append(t+3)
    rnd.shuffle(fillers)
    for i in range(0, len(fillers), 3):
        add(fillers[i:i+3])
    for i, j, k in product(range(pad), range(2), range(2)):
        add((24*n+i+1, 24*n+pad+(i+j)%pad+1, 24*n+2*pad+(i+k)%pad+1))
    N = 24*n+3*pad
    assert isqrt((N-6)//288) == q
    assert counts == {i: 4 for i in range(1, N+1)}
    assert 3*len(clauses) == 4*N
    print("q, pad, variables, labels, surviving labels", q, pad, N, len(clauses), len(images))


def large():
    M = 1 << 32784
    L = 100000*M**3
    assert isqrt((288*L*L+3-6)//288) == L-1
    cases = 0
    for k in (1, 2, 3, 101):
        d = (4*k*k + 134)//135
        assert 135*(d-1) < 4*k*k <= 135*d
        for q in (k*L, k*L+1, (k+1)*L-1):
            for N in (288*q*q+6, 288*(q+1)**2+3):
                assert isqrt((N-6)//288) == q and q//L == k
                assert N % 3 == 0 and (N-288*q*q)//3 >= 2
                assert N < 576*q*q and q < 2*k*L
                assert 256*N < 576*4*8640*L*L*d
                cases += 1
    print(cases, "integer endpoint cases at the actual alphabet")


if __name__ == "__main__":
    local()
    for q in (1, 2, 3, 5):
        for p in (2, 192*q+97):
            instance(q, p, 4096*q+p)
    large()
