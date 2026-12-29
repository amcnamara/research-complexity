"""Cell and incidence checks for the constant-box construction in layout.md.

Only the verification harness enumerates boxes, ports and layouts. Access
to table entries in one local tile is logged separately. Run with -B.
"""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"bit-two-ports"))
from copies import S, first_square, tiles
from refine import entry, neighbor, blank
from boundaries import answer, check_answer, face


def inverse(f):
    """Positive column preimages. Column zero is unused, n means absent."""
    n = len(f)
    back = [n]*n
    for i, j in enumerate(f):
        if 0 < j < n:
            assert back[j] == n
            back[j] = i
    return tuple(back)


def controls(n):
    for f in permutations(range(n)):
        yield "one", f
        yield "exit", tuple(n if j == 0 else j for j in f)
        # Keep the three missing rows in increasing pre-deletion
        # column order, enumerating each resulting table just once.
        for a, b in combinations(range(1, n), 2):
            if f.index(0) < f.index(a) < f.index(b):
                yield "three", tuple(0 if j in (a, b) else j for j in f)


def out(i, n):
    return 4*n-1 if i == 0 else 2*i-1


def incoming(j):
    return 2*j-2


def tile_at(n, get, x, y):
    """Tile columns start at the west wall of the inlet box.
    The neighboring eastern box is included. Directions S,E,N,W.
    """
    end = 4*n
    if y == 0:
        return entry if x == end-1 else neighbor if x == end else blank
    tail = 0 if x == end-1 else (x+1)//2 if x < 2*n-2 and x % 2 else None
    head = x//2+1 if x < 2*n-2 and not x % 2 else None
    side = [0]*4
    if tail is not None:
        live = get("f", tail) != 0
        if y == 1:
            side[3 if tail else 0] = 1
            side[2] = -int(live)
        elif live:
            side[0], side[2] = int(y <= tail+2), -int(y < tail+2)
    if head is not None:
        source = get("p", head)
        if y == 1:
            side[1], side[2] = -1, int(source != n)
        elif source != n:
            side[0], side[2] = -int(y <= source+2), int(y < source+2)
    if 2 <= y < n+2:
        i = y-2
        j = get("f", i)
        if j:
            a, b = out(i, n), end if j == n else incoming(j)
            lo, hi = min(a, b), max(a, b)
            direction = 1 if a < b else -1
            if lo < x <= hi:
                side[3] = direction
            if lo <= x < hi:
                side[1] = -direction
    return tuple(side)


@cache
def inspect(kind):
    pts = list(product(range(S+1), repeat=2))
    if kind == entry:
        data = {p: first_square(*p) for p in pts}
        expected = {S-1: 1, 2*S+S//2: -1}
    elif kind == neighbor:
        data = {(x, y): 1 if x == 0 and y <= 2 else 2 for x, y in pts}
        expected = {}
    else:
        if all(kind):
            assert kind[0] == -kind[2] and kind[1] == -kind[3]
            data = tiles["crossing"](kind)
        else:
            assert sum(map(abs, kind)) <= 2 and abs(sum(kind)) <= 1
            data = tiles["ordinary"](S, kind)
        expected = {d*S+S//2-int(d < 2): v for d, v in enumerate(kind) if v}
    faces, flux = tiles["inspect"](data)
    assert faces == ((sum(expected.values()),) if len(expected) == 1 else ())
    assert dict(flux) == expected
    walls = tuple(tuple(data[p] for p in line) for line in (
        [(u, 0) for u in range(S+1)], [(S, u) for u in range(S+1)],
        [(u, S) for u in range(S+1)], [(0, u) for u in range(S+1)]))
    return faces, walls


def upper(f):
    """Take all non-background vertices in either patch box, check
    every adjacent cell and all actual perimeter positions."""
    s, n = 4*S*len(f), len(f)
    left, right = answer(s), {}
    for i, target in enumerate(f):
        if target in (0, n):
            z = int(target == n)
            for data, x in ((left, s), (right, 0)):
                data[x, 4*i+2] = z
                data[x, 4*i+3] = 1-z
    k = f.count(0)+f.count(n)
    z = int(n in f)
    for is_right, data in enumerate((left, right)):
        words = {}
        for x, y in {(x-i, y-j) for x, y in data for i, j in product(range(2), repeat=2)
                     if 0 <= x-i < s and 0 <= y-j < s}:
            a, b, c, d = (data.get(p, 2) for p in
                          ((x, y), (x+1, y), (x+1, y+1), (x, y+1)))
            for u, word in enumerate(((a, b, c), (a, c, d))):
                if face(word):
                    words[x, y, u] = word
        if is_right == 0:
            check_answer(s, words)
        assert len(words) == k+2*(1-is_right)
        ring = tiles["rim"](0, 0, s, s)
        ports = [(data.get(p, 2), data.get(q, 2))
                 for p, q in zip(ring, ring[1:]+ring[:1])
                 if {data.get(p, 2), data.get(q, 2)} == {0, 1}]
        first = z ^ is_right
        assert ports == [(first, 1-first)]*k
        assert sum(map(face, words.values())) == (1-2*first)*k
        assert all(0 < y < s and (x == (0 if is_right else s) or 0 < x < s)
                   for x, y in data)
    return 2+2*k


def check(label, f):
    n = len(f)
    p = inverse(f)
    end = 4*n
    colors, found = {}, {}
    stats = Counter({label: 1})
    reads = set()

    def get(kind, j):
        reads.add((kind, j))
        return (f if kind == "f" else p)[j]

    background = (2,)*(S+1)
    for x, y in product(range(2*end), range(end)):
        reads.clear()
        kind = tile_at(n, get, x, y)
        assert len(reads) <= 2
        stats["two_reads"] += int(len(reads) == 2)
        faces, walls = inspect(kind)
        if faces:
            found[x, y] = faces[0]
        stats["crossings"] += int(isinstance(kind, tuple) and all(kind))
        if x:
            assert walls[3] == colors[x-1, y][1]
        else:
            assert walls[3] == background
        if y:
            assert walls[0] == colors[x, y-1][2]
        else:
            assert walls[0] == tuple({end*S-1: 0, end*S: 1}.get(x*S+j, 2) for j in range(S+1))
        if x == 2*end-1:
            assert walls[1] == background
        if y == end-1:
            assert walls[2] == background
        if x == end-1:
            seam = walls[1]
            if not y:
                assert seam == (1, 1, 1)+(2,)*(S-2)
            elif 0 <= y-2 < n and f[y-2] == n:
                assert seam == (2,)*(S//2-1)+(1, 0)+(2,)*(S//2)
            else:
                assert seam == background
        colors[x, y] = walls

    expected = {(out(i, n), 1): 1 for i in range(n) if not f[i]}
    expected.update({(incoming(j), 1): -1 for j in range(1, n) if p[j] == n})
    expected.update({(end, i+2): 1 for i, j in enumerate(f) if j == n})
    assert expected == found
    bit = int(n in f)
    assert sum(a for (x, _), a in found.items() if x < end) == 1-bit
    count = f.count(0)+bit
    assert count in (1, 3) and (count == 3) == (label == "three")
    assert len(found) == (2*count-1)
    stats["full"] = len(found)+upper(f)
    assert bit+(2*bit-1)*count == {"exit": 2, "one": -1, "three": -3}[label]
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    for size in range(3, 6):
        counts = Counter()
        for label, f in controls(size):
            counts.update(check(label, f))
        print(size, dict(counts))
