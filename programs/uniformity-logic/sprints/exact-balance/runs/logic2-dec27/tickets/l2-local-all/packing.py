"""Finite local count for saturated marks with an entirely lateral third layer.

No graph files or external libraries needed. Partial graphs omit all unknown
edges. Tests overestimate the possible set of further marked sites.
"""

from collections import Counter
from itertools import combinations, permutations, product
from profiles import edge, layers, valid


def base_tree():
    h = [set() for _ in range(22)]
    for i in range(3):
        edge(h, 0, 1+i)
        for j in range(2):
            edge(h, 1+i, 4+2*i+j)
            for k in range(2):
                edge(h, 4+2*i+j, 10+4*i+2*j+k)
    return h


def matchings(size):
    for u in combinations(range(4), size):
        for v in permutations(range(4), size):
            yield tuple(zip(u, v))


AUT = [p for p in permutations(range(4)) if p[0]//2 == p[1]//2]
MATCH = [list(matchings(k)) for k in range(5)]


def reps(size, actions):
    """One matching per orbit and its stabilizer. The unused action is kept."""
    seen = set()
    for m in MATCH[size]:
        if m in seen:
            continue
        fix = []
        for p, q, spare in actions:
            image = tuple(sorted((p[x], q[y]) for x, y in m))
            seen.add(image)
            if m == image:
                fix.append((p, q, spare))
        yield m, fix


def thirds():
    """Branches ordered so the three matching sizes satisfy u >= v >= w."""
    for u in range(2, 5):
        for v in range(u+1):
            for w in range(v+1):
                if v+w < 4 or u+v+w > 10:
                    continue
                for x, fx in reps(u, list(product(AUT, AUT, [None]))):
                    action = [(p, r, q) for p, q, _ in fx for r in AUT]
                    for y, fy in reps(v, action):
                        last = [(q, r, p) for p, r, q in fy]
                        for z, _ in reps(w, last):
                            g = base_tree()
                            for m, a, b in [(x, 10, 14), (y, 10, 18), (z, 14, 18)]:
                                for i, j in m:
                                    edge(g, a+i, b+j)
                            if min(map(len, g)) >= 2 and valid(g):
                                yield g


def grow(g, neighbours):
    h = [s.copy() for s in g] + [set()]
    for x in neighbours:
        edge(h, x, len(g))
    return h


def fourths(g):
    """One chosen saturated triple followed by unrestricted other blocks."""
    def more(h, ports):
        if not ports:
            yield h
            return
        x, *rest = ports
        for k in range(3):
            for ys in combinations(rest, k):
                b = grow(h, (x, *ys))
                if not k or girth_ok(b):
                    yield from more(b, [z for z in rest if z not in ys])

    free = [x for x in range(10, 22) if len(g[x]) == 2]
    by_branch = [[x for x in free if (x-10)//4 == j] for j in range(3)]
    for triple in product(*by_branch):
        h = grow(g, triple)
        if valid(h):
            yield from more(h, [x for x in free if x not in triple])


def girth_ok(g):
    # Also works for incomplete outer degrees.
    for r, ns in enumerate(g):
        a, b, c, _ = layers(g, r)
        if (len(b) != sum(len(g[x])-1 for x in a)
                or len(c) != sum(len(g[x])-1 for x in b)):
            return False
    return True


def dist(g):
    matrix = []
    for x in range(len(g)):
        d = [1000]*len(g)
        d[x] = 0
        todo = [x]
        for u in todo:
            for v in g[u]:
                if d[v] == 1000:
                    d[v] = d[u]+1
                    todo.append(v)
        matrix.append(d)
    return matrix


def lateral(g, c, d, spare):
    return all(g[x] & c or (x in spare and any(d[x][z] >= 6 for z in spare))
               for x in c)


def near(g, d):
    possible = []
    for r in range(1, 4):
        _, _, c, f = layers(g, r)
        # The route back through zero ends at an old layer-three site.
        if not any(x < 22 and g[x] <= c for x in f):
            continue
        if lateral(g, c, d, {x for x in c if len(g[x]) < 3}):
            possible.append(r)
    return possible


def finishable(h, c, fourth):
    """Reserve one saturation and allow every individually feasible lateral."""
    d = dist(h)
    free = {x for x in c if len(h[x]) < 3}
    for y in fourth-c:
        if not h[y] <= c:
            continue
        k = 3-len(h[y])
        choices = [x for x in free if d[x][y] >= 6]
        for selected in combinations(choices, k):
            if any(d[u][v] < 5 for u, v in combinations(selected, 2)):
                continue
            left = free - {x for x in selected if len(h[x]) == 2}
            if lateral(h, c, d, left):
                return True
    return False


def second(g, r, d):
    """Complete the list of distinct third-layer children at a second site."""
    _, b, c, f = layers(g, r)
    slots = [x for x in b for _ in range(3-len(g[x]))]
    eligible = {x for x in range(22, len(g)) if d[r][x] > 3 and len(g[x]) < 3}
    # All existing neighbours of a witnessing endpoint must become third sites.
    if not any(g[y] <= c | eligible and len(g[y]-c) <= len(slots) for y in f):
        return False
    if any(len(g[x]) == 3 and not (g[x] & (c | eligible)) for x in c):
        return False

    def pending(h, current, k):
        if k == len(slots):
            return finishable(h, current, f)
        x = slots[k]
        if pending(grow(h, [x]), current | {len(h)}, k+1):
            return True
        for y in eligible-current:
            if d[x][y] >= 6:
                nxt = [s.copy() for s in h]
                edge(nxt, x, y)
                if girth_ok(nxt) and pending(nxt, current | {y}, k+1):
                    return True
        return False

    return pending(g, c, 0)


def cases(g):
    d = dist(g)
    first = near(g, d)
    assert len(first) <= 2
    two = [x for x in range(4, 10) if second(g, x, d)]
    if not first:
        assert len(two) <= 4
    elif len(two) > 1:
        # If a neighbour really qualifies it must fill a missing lateral.
        # Recheck potential second sites after reserving just this one edge.
        for r in first:
            c = layers(g, r)[2]
            x = next(x for x in sorted(c) if not g[x] & c)
            for y in c:
                if len(g[y]) < 3 and d[x][y] >= 6:
                    h = [s.copy() for s in g]
                    edge(h, x, y)
                    dp = dist(h)
                    assert sum(second(h, v, dp) for v in two) <= 1
        assert len(two) <= 4
    return len(first), len(two)


if __name__ == "__main__":
    rows = Counter()
    three = closed = 0
    for g in thirds():
        three += 1
        for h in fourths(g):
            if min(map(len, h)) == 3:
                closed += 1
            else:
                rows[cases(h)] += 1
    print("third layers", three, "closed", closed)
    print("open", sum(rows.values()), sorted(rows.items()))
    assert (three, closed, sum(rows.values())) == (127, 6, 2588)
    assert rows == {(0, 0): 1760, (0, 1): 518, (0, 2): 104, (0, 3): 8,
                    (1, 0): 162, (1, 1): 28, (1, 2): 2,
                    (2, 0): 4, (2, 1): 2}
