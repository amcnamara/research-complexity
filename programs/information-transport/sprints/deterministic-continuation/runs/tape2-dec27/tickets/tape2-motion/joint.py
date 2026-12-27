"""Finite tests of the two simultaneous stopping targets in field.md."""
from collections import Counter
from itertools import groupby, pairwise, product

LEFT, RIGHT = -3, 3
H, U, R, T = 2, 2, 2, 7


def observe(route):
    # Edges are indexed by their right endpoint. Only contributions
    # inside the previously visited span count toward the clipped bill.
    edges = Counter()
    paid, clipped = [], []
    first = second = None
    for k, (x, y) in enumerate(pairwise(route), 1):
        e = max(x, y)
        assert abs(x-y) == 1
        edges[e] += 1
        if LEFT < e <= RIGHT and edges[e] <= H and len(clipped) < T:
            clipped.append((x, y))
        for p in (e-1, e):
            if LEFT <= p <= RIGHT and min(edges[p], edges[p+1]) >= U and p not in paid:
                paid.append(p)
        if first is None and len(paid) >= R:
            first = k
        if second is None and len(clipped) == T:
            second = k
        if first is not None and second is not None:
            yield route[:k+1], paid[:R], clipped, (first > second)-(first < second)
            return


def replace(route, zone):
    # Use the shortest possible internal walk at each substituted visit,
    # preserving its two local endpoints. Outside movement is unchanged.
    new = []
    for inside, portion in groupby(route, lambda p: p in zone):
        block = list(portion)
        if inside:
            a, b = block[0], block[-1]
            sign = 1 if b > a else -1
            block = list(range(a, b+sign, sign))
        new.extend(block)
    assert new[0] == route[0] and new[-1] == route[-1]
    return new


def check():
    stops = Counter()
    tests = shorter = lost = common = 0
    for steps in product((-1, 1), repeat=12):
        route = [0]
        for step in steps:
            route.append(route[-1]+step)
        for path, paid, clipped, order in observe(route):
            stops[order] += 1
            for p in range(LEFT-1, RIGHT+1):
                zone = range(p, p+2)
                new = replace(path, zone)
                old_local = [(x, y) for x, y in pairwise(path) if x not in zone]
                new_local = [(x, y) for x, y in pairwise(new) if x not in zone]
                assert old_local == new_local
                assert all(abs(x-y) == 1 for x, y in pairwise(new))
                edges = Counter(max(x, y) for x, y in pairwise(new))
                due = [s for s in paid if s not in zone]
                tx = [(x, y) for x, y in clipped if x not in zone]
                assert all(min(edges[s], edges[s+1]) >= U for s in due)
                assert all(sum(x == s for x in new[:-1]) >= U for s in due)
                assert Counter(tx) <= Counter(new_local)
                bill = sum(min(H, edges[e]) for e in range(LEFT+1, RIGHT+1))
                assert bill >= len(tx)
                tests += 1
                shorter += len(new) < len(path)
                lost += bill < T
                common += len(due) >= R/2 and len(tx) >= T/2 and len(new) < len(path)
    assert set(stops) == {-1, 0, 1} and lost and common
    return sorted(stops.items()), (tests, shorter, lost, common)


if __name__ == "__main__":
    print(check())
