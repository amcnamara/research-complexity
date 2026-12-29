"""All truth tables through four variables, independent of the graph proof."""
from itertools import product
from math import comb


def patterns(n):
    for pat in product((0, 1, None), repeat=n):
        mask = sum(1 << x for x in range(1 << n)
                   if all(b is None or (x >> i) & 1 == b for i, b in enumerate(pat)))
        yield mask, tuple(i for i, b in enumerate(pat) if b is not None)


def distances(n, cubes):
    # Each BFS edge adds one arbitrary product modulo two.
    full = (1 << (1 << n)) - 1
    paid = [-1] * (1 + full)
    paid[0] = 0
    layer = [0]
    while layer:
        new = []
        for f in layer:
            for c in cubes:
                g = f ^ c
                if paid[g] == -1:
                    paid[g] = paid[f] + 1
                    new.append(g)
        layer = new
    assert min(paid) == 0
    free = [min(v, paid[full ^ f]) for f, v in enumerate(paid)]
    return paid, free


def check(n):
    pats = list(patterns(n))
    assert len(pats) == 3**n
    paid, cost = distances(n, [c for c, _ in pats])
    full = len(paid) - 1
    zeros = [sum(1 << x for x in range(1 << n) if not (x >> i & 1))
             for i in range(n)]
    tables, faces, local = 0, 0, 0
    for f, t in enumerate(cost):
        tables += 1
        if t == 0:
            assert f in (0, full)
            continue
        loss, change, kill = [], [], []
        for i, mask in enumerate(zeros):
            # Copy each cofactor into both halves so all distances are
            # measured on exactly the same truth table domain.
            low, high = f & mask, f & ~mask
            f0 = low | (low << (1 << i))
            f1 = high | (high >> (1 << i))
            u, v = cost[f0], cost[f1]
            assert max(u, v) <= t
            loss.append(2*t-u-v)
            change.append(max(paid[f ^ f0], paid[f ^ f1]))
            assert change[-1] <= loss[-1]
            kill.append(t-min(u, v))
            local += 1
        for c, support in pats:
            if f & c not in (0, c):
                continue
            faces += 1
            h = len(support)
            assert t <= sum(change[i] for i in support)
            assert t <= sum(loss[i] for i in support)
            assert t <= 2*h * max(kill[i] for i in support)
    print(n, tables, max(paid), max(cost), local, faces)
    return tables, local, faces


def budget():
    for h in range(1, 33):
        q = 2*h-1
        assert 2*q**q <= (q+1)**q
        for l in range(1, 8):
            b = q*l
            assert q**b*(2**l-1) < (q+1)**b
            for n in range(1, 33):
                assert sum(comb(n, j) for j in range(min(b, n)+1)) <= (n+1)**b


if __name__ == '__main__':
    assert __debug__
    print('bits tables max-paid max-free cofactor-pairs constant-faces')
    print('totals', tuple(map(sum, zip(*(check(n) for n in range(5))))))
    budget()
