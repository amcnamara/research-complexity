"""Independent checks on the cited tile generator. Only fixed synthetic layouts."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from subprocess import check_output
from types import ModuleType

REV = "c0b6412568df691ae070706fa38f1510439fa803"
PATH = "programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py"
src = check_output(["git", "show", REV + ":" + PATH])
if sha256(src).hexdigest() != "15dbd5c10483f0cbf5eaa827d10961baee1ef5576a242147a26a2fc9f91dd964":
    raise ValueError("Cited tile source changed")
tile = ModuleType("tile_source")
exec(compile(src, PATH, "exec"), tile.__dict__)


def census(pixels, width):
    full = Counter()
    for x, y in product(range(width), range(36)):
        a, b, c, d = [pixels[p] for p in ((x, y), (x+1, y), (x+1, y+1), (x, y+1))]
        for j, word in enumerate(((a, b, c), (a, c, d))):
            if sorted(word) == [0, 1, 2]:
                # Parity of inversions in the cyclically ordered labels.
                inv = sum(u > v for i, u in enumerate(word) for v in word[i+1:])
                full[x, y, j, (-1)**inv] += 1
    return full


def templates():
    counts = {}
    for ports in product((-1, 0, 1), repeat=4):
        if ports.count(0) == 0:
            if ports[0] != -ports[2] or ports[1] != -ports[3]:
                continue
            pixels = tile.crossing(ports)
        elif ports.count(1) <= 1 and ports.count(-1) <= 1:
            pixels = tile.ordinary(36, ports)
        else:
            continue
        for k in range(37):
            for s, pt in enumerate(((k, 0), (36, k), (k, 36), (0, k))):
                orient = ports[s] * (1 if s < 2 else -1)
                expected = 2
                if orient and k in (17, 18):
                    expected = int((k == 18) ^ (orient < 0))
                assert pixels[pt] == expected
        counts[ports] = Counter(key[3] for key in census(pixels, 36).elements())
        assert counts[ports] == (Counter([sum(ports)]) if sum(ports) else Counter())
    assert len(counts) == 25

    inlet = tile.rectangle(72, 36, {(35, 0): 1, (18, 36): -1})
    expected = {(35, 0): 0, (36, 0): 1, (17, 36): 0, (18, 36): 1}
    for (x, y), c in inlet.items():
        if x in (0, 72) or y in (0, 36):
            assert c == expected.get((x, y), 2)
    assert not census(inlet, 72)
    patch = tile.ordinary(36, (0, 0, 0, 0))
    patch[16, 16], patch[17, 17] = 0, 1
    assert census(patch, 36) == Counter([(16, 16, 0, -1), (16, 16, 1, 1)])
    return counts


def layouts(counts):
    # Draw each entire path independently and compare against the local decoder,
    # which only inspects one candidate horizontal and one vertical route.
    directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    totals = Counter()
    for size, original in [
        (2, {0: 1}),
        (4, {0: 1, 2: 3, 3: 2}),
        (8, {0: 1, 2: 3, 4: 7, 7: 6, 6: 4}),
        (8, {0: 7, 4: 5, 1: 3, 3: 1, 2: 2}),
        (8, {0: 1, 5: 7, 3: 4}),  # mixed
    ]:
        endpoints = (set(original) ^ set(original.values())) - {0}
        for triple in (False, True):
            edges = dict(original)
            if triple:
                edges.update({size + v: size + u for u, v in original.items()})
                edges.update({2*size + u: 2*size + v for u, v in original.items()})
                edges[size] = 2*size
                edges.update({v: v for v in range(3*size, 4*size)})
            pred = {v: u for u, v in edges.items()}
            n = size * (4 if triple else 1)
            t = 2*n + 2
            colors = [int(v % size >= size//2) for v in range(n)]
            sides = [colors[v] ^ (v in edges and v not in pred) for v in range(n)]
            cols = [2*v + (t+2)*sides[v] for v in range(n)]
            drawing = defaultdict(lambda: [0]*4)

            def stroke(path):
                for (x, y), (a, b) in zip(path, path[1:]):
                    s = directions.index((a-x, b-y))
                    assert drawing[x, y][s] == drawing[a, b][s ^ 2] == 0
                    drawing[x, y][s] = -1
                    drawing[a, b][s ^ 2] = 1

            for u, v in edges.items():
                x, y, h = cols[u]+1 if u else t-1, cols[v], u+1
                path = [(x, k) for k in range(h)]
                path += [(k, h) for k in range(x, y, 1 if x < y else -1)]
                path += [(y, k) for k in range(h, -1, -1)]
                stroke(path)
            for v in edges.keys() & pred.keys():
                stroke([(cols[v], 0), (cols[v]+1, 0)])
            assert all(0 <= x < 2*t and 0 <= y < t for x, y in drawing)
            assert drawing[t-1, 0] == [0, 0, -1, 0]
            assert not any(drawing[t, 0] + drawing[t+2, 0])
            votes = Counter()
            for x, y in product(range(2*t), range(t)):
                if not y and x in (t-1, t):
                    continue
                state = tuple(drawing[x, y])
                assert state == tile.local_state(x, y, edges, pred, colors)
                for sign in counts[state].elements():
                    votes[(x >= t) ^ (sign < 0)] += 1
                totals["crossings"] += int(all(state))
            expected = Counter(colors[v] for v in endpoints)
            assert votes == (expected + expected + expected if triple else expected)
            if triple and len(expected) == 1:
                live = votes.total()
                assert 5*live >= 3*(live+2)
            totals["layouts"] += 1
            totals["faces with public pairs"] += votes.total() + 2*triple
    return totals


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    states = templates()
    print(len(states), "tile states, double inlet, public patch", dict(layouts(states)))
