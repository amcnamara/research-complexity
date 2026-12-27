"""Finite controls for the two rank tests and the shared certificate."""
from itertools import permutations, product

from cubes import bp
from drawing import faces


def same_rank(a, b):
    # Lists already in the relevant order. Close the first pair under
    # synchronous immediate successor and look for the last pair.
    if not a or not b:
        return False
    sa, sb = dict(zip(a, a[1:])), dict(zip(b, b[1:]))
    u, v = a[0], b[0]
    while u in sa and v in sb:
        u, v = sa[u], sb[v]
    return (u, v) == (a[-1], b[-1])


def euler_test(g, rot, order):
    pos = {v: i for i, v in enumerate(order)}
    darts = [(u, v) for u in order for v in sorted(g[u], key=pos.get)]
    succ = {(u, v): (v, row[(i+1) % 3])
            for v, row in enumerate(rot) for i, u in enumerate(row)}
    assert set(succ) == set(darts) == set(succ.values())
    # Greedy least elements of disjoint orbits in lexicographic order.
    used, reps = set(), []
    for d in darts:
        if d not in used:
            reps.append(d)
            e = d
            while e not in used:
                used.add(e)
                e = succ[e]
            assert e == d
    edges = [(u, v) for u, v in darts if pos[u] < pos[v]]
    target = sorted([(u, u) for u in order] + reps[2:],
                    key=lambda t: (pos[t[0]], pos[t[1]]))
    return len(reps) >= 2 and same_rank(edges, target)


def examples():
    cube = [{i ^ b for b in (1, 2, 4)} for i in range(8)]
    k33 = [{j for j in range(6) if (j < 3) != (i < 3)} for i in range(6)]
    k4 = [set(range(4))-{i} for i in range(4)]
    for g, count, bip in ((cube, 2, True), (k33, 0, True), (k4, 2, False)):
        n = len(g)
        assert bp.cubic(g) and (bp.parts(g) is not None) == bip
        passed = 0
        for mask in product((False, True), repeat=n):
            rot = [sorted(a, reverse=b) for a, b in zip(g, mask)]
            euler = 2*faces(g, rot) == n+4
            passed += euler
            for j in range(n):
                order = [(j+i) % n for i in range(n)]
                for ids in (order, order[::-1]):
                    assert euler_test(g, rot, ids) == euler
        assert passed == count
        print(n, "vertices, rotations", 2**n, "Euler", passed, "bipartite", bip)
    # Vary just the order on one cube with one fixed plane certificate.
    rot = [[i ^ b for b in (1, 2, 4)][::-1 if i.bit_count() % 2 else 1] for i in range(8)]
    assert faces(cube, rot) == 6
    votes = {0, 2, 5, 7}
    total = bad = true = 0
    for ids in permutations(range(8)):
        good = [v for v in ids if v in votes]
        rest = [v for v in ids if v not in votes]
        assert same_rank(good, rest) and not same_rank(good[:-1], rest)
        assert euler_test(cube, rot, ids)
        true += ids[0] in votes
        total += 1
        # Deliberately discard the fixed rotation and sort by this order.
        other = [sorted(row, key=ids.index) for row in cube]
        bad += 2*faces(cube, other) == 12
    print("orders", total, "fixed true", true, "sorted Euler", bad)
    assert 2*true == total and bad == 0


if __name__ == "__main__":
    examples()
