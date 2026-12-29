"""Exhaust a small family of mixed lower layouts and all two-tile observations."""
from collections import Counter
from itertools import combinations, product
from tiles import T, kind, step


def balance():
    """Numerical budget and report tests at sizes meeting both hypotheses."""
    total = 0
    for p, r in product((1, 2, 3, 8), (1, 2, 7)):
        n = 4*r+3
        h = (p+1)*(n+2)
        l = max(2*(h+2), 12*(p+r+1)+2)
        m = (l-2)//3
        s = T*l*4
        d = 1 << ((s//16).bit_length()-1)
        # Each triple is (full faces below, lower cancellations, erased extras
        # outside the top-slot allocation for the unsigned statistic).
        samples = [(1, 0, 0), (3, 1, 1), (5, 1, 2), (3, 0, 1),
                   (4*l*l+1, 2*l*l-1, 2*l*l)]
        for signed in (True, False):
            extra = (4 if signed else 8)*p*l*l
            assert extra <= d*d
            reserve = 0 if signed else m
            block = (extra-reserve)//(2*p)
            assert block >= 2*l*l+(not signed)
            assert extra-reserve-p >= n-1 and m >= 4*(p+r+1)
            for (faces, pairs, unsigned), slots in product(samples, (0, 1, 3)):
                loss = pairs if signed else unsigned+slots
                remaining = extra+1-loss
                assert remaining > 0
                if signed:
                    assert remaining+pairs == extra+1
                else:
                    assert remaining*2+2*slots+faces == 2*extra+3
                total += 1
    print(total, "report and size checks")


def audit():
    # Side chosen for exhaustive enumeration, below the asymptotic site threshold.
    l, p = 4, 2
    s = l*T
    a = (s//16).bit_length()-1
    d = 1 << a
    size = 4*p*l*l
    block = size//(2*p)
    assert size <= d*d
    coords = tuple((4+4*(i % d), 4+4*(i//d)) for i in range(size))
    assert all(3 < x <= s//4 and 3 < y <= s//4 for x, y in coords)
    assert len(set(coords)) == size
    assert max(x for x, _ in coords)+2 < s//2 < s-T-2
    assert s >= 108*l

    inlet = (l-1, 0)
    fixed = (inlet, (l-1, 1))
    choices = [((x, 1), (x-1, 1)) for x in range(l-1, 0, -1)]
    choices += [((x, y), (x, y+1)) for x in range(l) for y in range(1, l-1)]
    switch = [((l-1, y), (l, y)) for y in (2, 3)]
    points = set(product(range(l), range(l)))
    observed = sorted(points-{inlet}-{e[0] for e in switch})
    masks = {v: sum(1 << i for i, edge in enumerate(choices) if v in edge)
             for v in observed}
    assert max(m.bit_count() for m in masks.values()) <= 4

    def state(bits, active):
        walls = {v: [0]*4 for v in points | {e[1] for e in switch}}
        for u, v in [fixed]+[e for i, e in enumerate(choices) if bits >> i & 1]+(
                switch if active else []):
            j = step.index((v[0]-u[0], v[1]-u[1]))
            assert walls[u][j] == walls[v][j-2] == 0
            walls[u][j], walls[v][j-2] = -1, 1
        signed = Counter(z for v in points-{inlet} if kind(walls[v]) == "ends"
                         for z in walls[v] if z)
        assert signed[1]-signed[-1] == 1-2*active
        assert all(walls[v] == [0, 0, 0, int(active)] for _, v in switch)
        return {v: tuple(walls[v]) for v in observed}, min(signed[1], signed[-1])

    histogram = Counter()
    states = []
    for bits in range(1 << len(choices)):
        data, pairs = state(bits, True)
        assert pairs <= block
        for j in range(2*p):
            removed = set(range(j*block, j*block+pairs))
            assert len(removed) == pairs and max(removed, default=0) < size
            assert size-len(removed)+1+pairs == size+1
        states.append(data)
        histogram[pairs] += 1

    tests = 0
    for x, y in product(range(1, l-1), range(2, l)):
        bits = sum(1 << i for i, ((u, v), (w, z)) in enumerate(choices)
                   if (u > x and w < u) or (u == x and z > v and z <= y))
        control, pairs = state(bits, False)
        assert pairs == 0
        assert state(bits, True) == (control, 1)
        for u, v in combinations(observed, p):
            mask = masks[u] | masks[v]
            good = [j for j in range(len(states)) if (j ^ bits) & mask == 0]
            assert len(good) == 1 << (len(choices)-mask.bit_count())
            assert all(states[j][t] == control[t] for j in good for t in (u, v))
            tests += 1
    print(len(states), "mixed settings, cancellation counts", sorted(histogram.items()))
    print(tests, "two-tile observations, each tested on all agreeing assignments")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    audit()
    balance()
