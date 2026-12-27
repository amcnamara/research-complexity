"""Try to lose or duplicate labelled decodings in the two-bit ends example."""
from collections import Counter, deque
from hashlib import sha256
from itertools import combinations, permutations, product
from math import factorial
from pathlib import Path
import sys

# Use the pinned pointed tests as the system under test. Decode independently
# from the whole unpointed graph by a diameter and sorted degrees.
parent = Path(__file__).resolve().parent.parent / "logic-symmetry-simple"
for name, digest in (
    ("layout.py", "03adce6f3d547340a594a95c58215030172907438d0b667e66b187f9c19b7548"),
    ("transfer.py", "03c6ab6b8305cdbfe4057fd7f1fe62e6f3a68a5641fc59869ac3bc3a43bb55b9"),
):
    assert sha256((parent / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(parent))
from transfer import enabled_defect, starts  # noqa: E402

L = 8
ARMS = range(3, L + 2)
OFFSET = 2 + sum(ARMS)


def slots(order, m):
    """Labels on the structural slots, followed by the three ranked lists."""
    assert len(order) == OFFSET + 3 * m and len(set(order)) == len(order)
    i = 2
    paths = {}
    for d in ARMS:
        paths[d] = order[i:i+d]
        i += d
    return (order[0], order[1], paths, order[i:i+m], order[i+m:i+2*m], order[i+2*m:])


def encode(order, second):
    """Use correct bits even if the outer sentence is false."""
    m = len(second)
    _, c, paths, a, left, right = slots(order, m)
    g = [set() for _ in order]

    def join(x, y):
        g[x].add(y)
        g[y].add(x)

    for path in paths.values():
        for x, y in zip((c,) + path[:-1], path, strict=True):
            join(x, y)
    for d, side in enumerate((a, left, right), 3):
        for x in side:
            join(x, paths[d][0])
    for i in range(m):
        for j in range(i+1):
            join(a[i], left[j])
            join(a[second[i]], right[j])
        if i != m-1 or i != second[0]:
            join(a[i], paths[6][0])
        if second[0] == m-1:
            join(a[i], paths[7][0])
    return g


def distances(g, root):
    dist = {root: 0}
    todo = deque([root])
    while todo:
        x = todo.popleft()
        for y in g[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                todo.append(y)
    return dist


def decode(g):
    """Inverse without a start, also rejecting inputs outside the guard."""
    m, rem = divmod(len(g) - OFFSET, 3)
    core = {i for i, s in enumerate(g) if s}
    if m < 1 or rem or len(core) != len(g) - 1:
        return None
    iso, = set(range(len(g))) - core
    D = {x: distances(g, x) for x in core}
    if len(D[next(iter(core))]) != len(core):
        return None
    diam = max(max(row.values()) for row in D.values())
    ends = [(x, y) for x, y in combinations(core, 2) if D[x][y] == diam]
    if diam != 2*L + 1 or len(ends) != 1:
        return None
    p, q = ends[0]
    middle = [x for x in core if {D[x][p], D[x][q]} == {L, L+1}]
    hubs = [x for x in middle if len(g[x]) > 2]
    if len(middle) != 2 or len(hubs) != 1:
        return None
    c, = hubs
    structural = [iso, c]
    markers = {}
    for d in ARMS:
        leaves = [x for x in core if len(g[x]) == 1 and D[c][x] == d]
        if len(leaves) != 1:
            return None
        t, = leaves
        path = sorted((x for x in core if x != c and D[c][x] + D[x][t] == d),
                      key=D[c].get)
        if len(path) != d:
            return None
        markers[d] = path[0]
        structural.extend(path)
    if len(set(structural)) != OFFSET:
        return None
    data = core.difference(structural)
    rows, left, right = [g[markers[d]] & data for d in (3, 4, 5)]
    if any(len(side) != m for side in (rows, left, right)) or rows | left | right != data:
        return None
    def rank(side, other, reverse=False):
        return tuple(sorted(side, key=lambda x: len(g[x] & other), reverse=reverse))
    a = rank(rows, left)
    b = rank(left, rows, True)
    h = rank(right, rows, True)
    second = tuple(a.index(x) for x in rank(rows, right))
    order = tuple(structural) + a + b + h
    # Ties or misplaced incidences cannot pass reconstruction.
    if second[0] != m-1 or encode(order, second) != g:
        return None
    return order, second


def assignments(m):
    """Fixed three sets, all rankings of each, and all second orders."""
    physical = tuple(reversed(range(OFFSET + 3*m)))
    _, _, _, a, b, h = slots(physical, m)
    counts = Counter()
    seen = set()
    for x, y, z, s in product(permutations(a), permutations(b), permutations(h), permutations(range(m))):
        order = physical[:OFFSET] + x + y + z
        g = encode(order, s)
        key = tuple(frozenset(g[v]) for v in a)  # all variable edges meet a row
        assert key not in seen
        seen.add(key)
        good = s[0] == m-1
        assert decode(g) == ((order, s) if good else None)
        assert (not starts(g)) == good
        if good:
            counts[s] += 1
    assert len(seen) == factorial(m)**4
    assert len(counts) == factorial(m-1)
    assert set(counts.values()) == {factorial(m)**3}
    n = len(physical)
    assert sum(counts.values()) * (factorial(n) // factorial(m)**3) == factorial(n)*factorial(m-1)
    print("rows", m, "rankings", len(seen), "accepted", sum(counts.values()),
          "per good second order", set(counts.values()).pop(), flush=True)


def delete(g, victim):
    def compress(y):
        return y - int(y > victim)
    return [{compress(y) for y in s if y != victim}
            for x, s in enumerate(g) if x != victim]


def twin(g, x, joined):
    h = list(map(set, g))
    h.append(set(g[x]) | ({x} if joined else set()))
    for v in h[-1]:
        h[v].add(len(g))
    return h


def damage():
    order = tuple(range(OFFSET + 9))
    s = (2, 0, 1)
    g = encode(order, s)
    iso, c, paths, a, _, _ = slots(order, 3)
    assert not starts(g)
    checks = Counter()

    def fail(h, kind):
        assert decode(h) is None
        if sum(not row for row in h) == 1:
            assert any(enabled_defect(h, i) for i, row in enumerate(h) if row)
            checks[kind] += 1
        else:
            assert not starts(h)
            checks["guard"] += 1

    # Preserve size while replacing a different vertex by a twin.
    for x in order:
        fail(delete(g, x), "deleted")
        for joined in (False, True):
            h = twin(g, x, joined)
            fail(h, "copied")
            for y in order:
                if y != x:
                    fail(delete(h, y), "replaced")
    print("vertex attacks", dict(checks), flush=True)
    for mask in range(1, 64):
        h = list(map(set, g))
        for i, (v, d) in enumerate(product(a, (6, 7))):
            if mask >> i & 1:
                w = paths[d][0]
                h[v] ^= {w}
                h[w] ^= {v}
        assert decode(h) is None and starts(h)
    print("bit changes rejected", 63, flush=True)

    # Slide only a subset of the five shorter branches across the central edge.
    # The two complete choices have identical long paths but different centers.
    other = paths[L+1][0]
    shorter = [paths[d][0] for d in range(3, L)]
    shifted = (iso, other) + order[2:2+sum(range(3, L))] + paths[L+1][1:] + (
        c,) + paths[L] + order[OFFSET:]
    for mask in range(32):
        h = list(map(set, g))
        for i, v in enumerate(shorter):
            if mask >> i & 1:
                h[c].remove(v)
                h[other].add(v)
                h[v] ^= {c, other}
        if mask in (0, 31):
            expected = order if mask == 0 else shifted
            assert decode(h) == (expected, s)
            assert not starts(h)
            assert (h == g) == (mask == 0)
        else:
            assert decode(h) is None and starts(h)
    print("midpoint moves accepted", [0, 31], "of 32 masks")


if __name__ == "__main__":
    for size in (1, 2, 3):
        assignments(size)
    damage()
