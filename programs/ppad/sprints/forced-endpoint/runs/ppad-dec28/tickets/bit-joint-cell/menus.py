"""Finite incidence tests for avoidance.md and rank.md. Run with python3 -B."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import prod


def dot(x, y):
    return (x & y).bit_count() % 2


def span(gens):
    space = {0}
    for a in gens:
        space |= {v ^ a for v in space}
    return space


def triangle():
    # Each edge of the triangle has five parallel coordinates. T uses the first
    # two on each. The extra reading is the XOR of the last three edge bits,
    # one per bundle, in addition to the two independent incidence parities.
    u, v, w = (31 << j for j in (0, 5, 10))
    t = 3 + (3 << 5) + (3 << 10)
    readings = (u ^ v, v ^ w, 16 + (16 << 5) + (16 << 10))
    assert all((e & t).bit_count() == 4 for e in (u ^ v, v ^ w, u ^ w))
    assert all(2*(q & t).bit_count() < q.bit_count() for q in span(readings)-{0})
    good, bad = 1+2+32, 1+32+1024
    rows = defaultdict(list)
    for x in range(1 << 15):
        a, b, c = ((x & e).bit_count() for e in (u, v, w))
        changes = (1+a-c, b-a, c-b)
        rows[tuple(dot(x, r) for r in readings)].append((x, changes))
    assert len(rows) == 8
    trials = 0
    for fiber in rows.values():
        # The triangle choice cancels. A two-edge path with one repeated
        # edge type and three different coordinates gives coefficient -1/4.
        for mask, scaled in ((bad, 0), (good, -1)):
            total = sum((-1)**dot(mask, x)*prod(d[i]-1 for i in range(3))
                        for x, d in fiber)
            assert 4*total == scaled*len(fiber)
        attained = {d for _, d in fiber}
        for offers in product(*(set(col) for col in zip(*attained))):
            assert any(all(x != c for x, c in zip(ds, offers)) for ds in attained)
            trials += 1
    print("triangle fibers, triples of attainable offers", len(rows), trials)


def bases(n):
    # One reduced row echelon basis per binary subspace.
    for rank in range(n+1):
        for pivots in combinations(range(n), rank):
            choices = []
            for p in pivots:
                tail = [1 << j for j in range(p+1, n) if j not in pivots]
                choices.append([1 << p | a for a in span(tail)])
            yield from product(*choices)


def four_cells():
    # Five directed wires with both signs and one paired target.
    changes = []
    for x in range(64):
        a, b, c, d, e, f = [(x >> i) & 1 for i in range(6)]
        changes.append((1+a+e-d, b-a-2*f, c-b-e, d-c))
    parities = [sum((v % 2) << i for i, v in enumerate(ds)) for ds in changes]
    assert set(parities) == {i for i in range(16) if i.bit_count() % 2}
    # Each setting offers just one (cell, odd integer). One global output
    # indexes these offers, with decoding allowed to depend on the readings.
    pairs = sorted({(i, v) for ds in changes for i, v in enumerate(ds) if v % 2})
    assert len(pairs) == 9
    hit = {(i, v): sum(1 << x for x, d in enumerate(changes) if d[i] == v)
           for i, v in pairs}
    menus = []
    for k in range(1, len(pairs)+1):
        for offers in combinations(pairs, k):
            inputs = 0
            for offer in offers:
                inputs |= hit[offer]
            support = sum(1 << i for i in {i for i, _ in offers})
            menus.append((k, inputs, support, offers))
    # Work per input fiber. Both the exact joint minimum and the one-cell
    # minimum are determined by this fiber alone, up to renaming registers.
    def inspect(xs):
        mask = sum(1 << x for x in xs)
        k, _, support, offers = next(m for m in menus if not mask & ~m[1])
        single = next((j for j, inputs, s, _ in menus
                       if s.bit_count() == 1 and not mask & ~inputs), None)
        pp = {parities[x] for x in xs}
        # All four supports have size <= 3, so every offered row lies in (7).
        dual = next(q for q in range(1, 16)
                    if not q & ~support and all(dot(q, p) for p in pp))
        # At a unit witness restrict only the other offered cells.
        for i in range(4):
            if 1 << i not in pp:
                continue
            assert dual >> i & 1
            local = {changes[x][i] for x in xs if parities[x] & support == 1 << i}
            assert local and local <= {v for a, v in offers if a == i}
        return k, single, dual, support

    data, trials, fibers = Counter(), 0, 0
    seen = set()
    for basis in bases(6):
        key = frozenset(span(basis))
        assert key not in seen
        seen.add(key)
        by_y = defaultdict(list)
        for x in range(64):
            by_y[tuple(dot(x, r) for r in basis)].append(x)
        rank = len(basis)
        assert len(by_y) == 1 << rank
        fibers += len(by_y)
        demand, single, covering = [], [], []
        space = {0}
        for xs in by_y.values():
            k, j, q, support = inspect(xs)
            demand.append(k)
            single.append(j)
            if q not in space:
                covering.append((q, support))
                space |= {q ^ v for v in space}
        assert len(covering) <= rank+1
        assert all(any(q >> i & 1 for q, _ in covering) for i in range(4))
        K = max(demand)
        assert 4 <= sum(s.bit_count() for _, s in covering) <= (rank+1)*K
        old = None if None in single else max(single)
        assert old is None or K <= old
        data[rank, K, old] += 1
        trials += 1
    assert trials == 2825
    print("spaces, fibers, menus per fiber available", trials, fibers, len(menus))
    print("rank, least joint settings, least affine-only settings, spaces gaining")
    for r in range(7):
        best = min(k for a, k, _ in data if a == r)
        prior = min((j for a, _, j in data if a == r and j is not None), default=None)
        gain = sum(n for (a, k, j), n in data.items() if a == r and (j is None or k < j))
        print(r, best, prior, gain)


if __name__ == "__main__":
    triangle()
    four_cells()
