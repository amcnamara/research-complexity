"""Test the local router in seam.md on small partial injections.
The audit enumerates words and walls. The generator never does.
"""

from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"bit-two-ports"))
from refine import S, blank, entry, neighbor, sides, refine, inspect, tiles
from boundaries import answer, face

SOUTH, EAST, NORTH, WEST = range(4)


def charge(v, pred, succ):
    return int(v in pred)-int(v in succ)


def right(v, pred, succ, colors):
    return colors[v] ^ (charge(v, pred, succ) < 0)


def local(x, y, succ, pred, colors):
    """Incident directions from one possible column owner and one row owner."""
    n = len(colors)
    t = 2*n+2
    if y == 0:
        return entry if x == t-1 else neighbor if x == t else blank

    def column(v):
        return 2*v+(t+2)*right(v, pred, succ, colors)

    wall = [0]*4
    if (x, y) == (t-1, 1):
        wall[SOUTH] = 1
    raw = x-(t+2)*int(x >= t)
    v = raw//2
    if 1 <= v < n and column(v) == x-raw % 2:
        stop = n+1+v
        if raw % 2 and v in succ:
            wall[SOUTH] = -int(v+1 < y <= stop)
            wall[NORTH] = int(v+1 <= y < stop)
        if not raw % 2 and v in pred:
            wall[SOUTH] = int(pred[v]+1 < y <= stop)
            wall[NORTH] = -int(pred[v]+1 <= y < stop)

    a = b = None
    if 1 <= y <= n and y-1 in succ:
        u = y-1
        a = column(u)+1 if u else t-1
        b = column(succ[u])
    elif n+2 <= y <= 2*n:
        v = y-n-1
        c = column(v)
        end = t-1+right(v, pred, succ, colors)
        if v in pred or v in succ:
            a = c if v in pred else end
            b = c+1 if v in succ else end
    if a is not None:
        assert a != b
        lo, hi = sorted((a, b))
        direction = 1 if a < b else -1
        if lo < x <= hi:
            wall[WEST] = direction
        if lo <= x < hi:
            wall[EAST] = -direction
    return tuple(wall)


def coarse(kind, is_right):
    if kind in (entry, neighbor) or sum(map(abs, kind)) != 1:
        return refine(kind, is_right)
    outer = EAST if is_right else WEST
    assert kind[outer]
    last = 0 if is_right else 2
    line = sides(outer, outer ^ 2)
    return {(i, 1): kind if i == last else tuple(t*kind[outer] for t in line)
            for i in range(3)}


@cache
def measure(kind, east=False, slots=(), supplied=False):
    if not slots and not supplied:
        faces, ports, walls, _ = inspect(kind)
        return faces, dict(ports), walls
    assert sum(map(abs, kind)) <= 1 and not kind[EAST if east else WEST]
    data = tiles["ordinary"](S, kind)
    if supplied:
        data.update(answer(S))
    for j, bit in slots:
        for u in (0, 1):
            p = (S if east else 0, 4*j+2+u)
            assert data[p] == 2
            data[p] = bit ^ u
    faces, entries = tiles["inspect"](data)
    ports = dict(entries)
    assert len(faces) == len(ports)+2*supplied
    if supplied:
        x = S//2
        a, b, c, d = data[x, x], data[x+1, x], data[x+1, x+1], data[x, x+1]
        assert (a, b, c, d) == (0, 2, 1, 2) and face((a, b, c)) == -face((a, c, d))
    walls = tuple(tuple(data[p] for p in pts) for pts in (
        [(i, 0) for i in range(S+1)], [(S, i) for i in range(S+1)],
        [(i, S) for i in range(S+1)], [(0, i) for i in range(S+1)]))
    return faces, ports, walls


def port_test(faces, ports, bit, half):
    """Every subset copy of every full face, including reversed copies."""
    assert len(ports) <= 3 and sum(faces) == sum(ports.values())
    if not faces:
        return 0, 0
    assert sum(faces) and (half ^ (sum(faces) < 0)) == bit
    total = corrections = 0
    for n in range(1, len(ports)+1):
        for tag in combinations(sorted(ports), n):
            sign = ports[tag[0]]
            against = [p for p in ports if ports[p] != sign]
            witnesses = list(combinations(against, 2))
            assert len(witnesses) <= 1
            assert half ^ (sign < 0) ^ bool(witnesses) == bit
            total += len(faces)
            corrections += len(faces)*bool(witnesses)
    return total, corrections


def layout(succ, colors, bit, votes, seed):
    n = len(colors)
    t = 2*n+2
    pred = {v: u for u, v in succ.items()}
    small, patches = {}, {}
    stats = Counter(layouts=1)
    expected = Counter()
    for x, y in product(range(2*t), range(t)):
        kind = local(x, y, succ, pred, colors)
        if kind not in (entry, neighbor):
            if all(kind):
                assert kind[SOUTH] == -kind[NORTH] and kind[WEST] == -kind[EAST]
                stats["crossings"] += 1
            else:
                assert sum(map(abs, kind)) <= 2 and abs(sum(kind)) <= 1
                if sum(kind):
                    assert x in (t-1, t) and n+2 <= y <= 2*n
        for (a, b), state in coarse(kind, x >= t).items():
            small[3*x+a, 3*y+b] = state

    for v in range(1, n):
        sign = charge(v, pred, succ)
        if not sign:
            continue
        h = right(v, pred, succ, colors)
        y = 3*(n+1+v)+1
        expected[3*t-1+h, y] += sign
        stats["terminals"] += 1
        if bit != colors[v]:
            stats["flipped"] += 1
            w = (seed+v) % 4
            patches[y] = ((2*w, bit), (2*w+1, bit))

    upper = 3*t-1
    assert len(votes) in (1, 3)
    vote = sum(2*b-1 for _, b in votes)
    assert (vote > 0) == bit
    patches[upper] = votes
    for y, pairs in patches.items():
        signed = sum(2*z-1 for _, z in pairs)
        expected[3*t-1, y] -= signed
        expected[3*t, y] += signed

    found = Counter()
    colors_at = {}
    clear = (2,)*(S+1)
    for x, y in product(range(6*t), range(3*t)):
        state = small.get((x, y), blank)
        if y in patches and x in (3*t-1, 3*t):
            left = (x == 3*t-1)
            record = measure(state, left, patches[y], y == upper and left)
        else:
            record = measure(state)
        faces, ports, walls = record
        actual, corrected = port_test(faces, ports, bit, x >= 3*t)
        stats["copied"] += actual
        stats["corrected"] += corrected
        stats["full"] += len(faces)
        if faces:
            found[x, y] = sum(faces)
        if x:
            assert walls[WEST] == colors_at[x-1, y][EAST]
        else:
            assert walls[WEST] == clear
        if y:
            assert walls[SOUTH] == colors_at[x, y-1][NORTH]
        else:
            assert walls[SOUTH] == tuple({3*t*S-1: 0, 3*t*S: 1}.get(x*S+i, 2)
                                         for i in range(S+1))
        if x == 6*t-1:
            assert walls[EAST] == clear
        if y == 3*t-1:
            assert walls[NORTH] == clear
        colors_at[x, y] = walls
    assert found == expected and sum(found.values()) == 1
    assert (sum(w for (x, _), w in found.items() if x >= 3*t) > 0) == bit
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    cases = {b: [] for b in (0, 1)}
    for n in (1, 3):
        for slots in combinations(range(4), n):
            for tags in product((0, 1), repeat=n):
                b = int(sum(tags)*2 > n)
                cases[b].append(tuple(zip(slots, tags)))
    counts = Counter()
    for graph in tiles["possibilities"]():
        for tail, b in product(product((0, 1), repeat=3), (0, 1)):
            i = counts["layouts"]//2
            counts.update(layout(graph, (0,)+tail, b, cases[b][i % len(cases[b])], i))
    for b, ballots in cases.items():
        for ballot in ballots:
            for left in (True, False):
                faces, ports, _ = measure(blank, left, ballot, left)
                port_test(faces, ports, b, not left)
    print(dict(counts), "ballots", sum(map(len, cases.values())))
