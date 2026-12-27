"""Actual plane rotations, point reads, cuts and seam tests for doubled squares."""
from hashlib import sha256
from pathlib import Path
from random import Random
import sys
from pole import P, PORT, GOOD, TRACE, designate, deletions

source = Path(__file__).resolve().parents[1]/"logic-clock-planar"
assert sha256((source/"certificate.py").read_bytes()).hexdigest() == (
    "691884bdbdcd087ce289551b656715859e59834a32f09a6eb1d40083d336b674")
sys.path.insert(0, str(source))
from certificate import euler

DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def word(j, length):
    assert 0 <= j <= length-5
    return "110"+"0"*j+"1"+"0"*(length-4-j)


def neighbor(site, direction, side):
    sheet, x, y = site
    a, b = DIRECTIONS[direction]
    if 0 <= x+a < side and 0 <= y+b < side:
        return sheet, x+a, y+b
    return None


def grid(s, sheets=2, twist=False):
    answer = {}
    for sheet in range(sheets):
        for y in range(s):
            for x in range(s):
                point = sheet, x, y
                other = sheet ^ (3 if twist and x == y == 0 else 1)
                answer[point] = other, x, y
    return answer


def seam(mate, s):
    for x, y in mate.items():
        if y is None:
            continue
        assert mate[y] == x
        for k in range(4):
            a, b = neighbor(x, k, s), neighbor(y, k, s)
            if (a is None) != (b is None):
                return False
            if a is not None and any(neighbor(a, i, s) is None for i in range(4)):
                if mate[a] != b:
                    return False
    return True


def core(s, d=3, sheets=2, twist=False):
    # Ring bits code the two sheets times the three signs in these fixtures.
    length = 4*d
    mate = grid(s, sheets, twist)
    start = {v: length*i for i, v in enumerate(mate)}
    ends, turns = [], []
    for v, base in start.items():
        sheet, x, y = v
        tag = 3*(sheet % 2) + 1 + (x > y) - (x < y)
        bits = word(tag, length)
        assert [i for i in range(length) if (bits+bits)[i:i+2] == "11"] == [0]
        for j, b in enumerate(bits):
            k, t = divmod(j, d)
            a = neighbor(v, k, s)
            if a is None:
                outside = start[mate[v]] + j
            else:
                outside = start[a] + ((k+2) % 4)*d + d-1-t
            nxt, prev = base+(j+1) % length, base+(j-1) % length
            ports = [nxt, prev, outside] if b == "0" else [nxt, outside, prev]
            ends.append(ports)
            turns.append([prev, outside, nxt] if sheet % 2 == 0 else [prev, nxt, outside])
    g = list(map(set, ends))
    assert all(len(r) == 3 and i not in r and all(i in g[j] for j in r)
               for i, r in enumerate(g))
    return g, ends, turns


def expand(ends, turns):
    # Start with the three external neighbors in cyclic order. Replace each
    # core vertex with a triangle, then use the ten further substitutions.
    order = list(range(23*len(ends)))
    Random(268).shuffle(order)
    ids = [tuple(order[23*i:23*i+23]) for i in range(len(ends))]
    rot = [None]*len(order)
    for i, row in enumerate(ends):
        outer = [ids[y][PORT[ends[y].index(i)]] for y in row]
        perm = [row.index(y) for y in turns[i]]
        local = {}

        def triangle(cycle, nbr):
            for j, v in enumerate(cycle):
                local[v] = [nbr[j], cycle[(j+1) % 3], cycle[j-1]]

        triangle(perm, [-1-x for x in perm])
        a = 3
        for u, old in TRACE:
            nodes = [u, a, a+1]
            a += 2
            around = local.pop(u)
            cycle = [nodes[old.index(x)] for x in around]
            for v, x in zip(cycle, around):
                if x >= 0:
                    local[x][local[x].index(u)] = v
            triangle(cycle, around)
        for u in range(23):
            assert set(x for x in local[u] if x >= 0) == P[u]
            rot[ids[i][u]] = [ids[i][x] if x >= 0 else outer[-1-x] for x in local[u]]
    return list(map(set, rot)), rot, ids


def no_separator(g):
    # Check connectivity and articulation vertices with zero or one point
    # removed. This tests all pairs without a new traversal for each pair.
    n = len(g)
    sys.setrecursionlimit(max(4000, 3*n))
    for omit in range(-1, n):
        time = 0
        seen = [0]*n

        def dfs(u, parent):
            nonlocal time
            time += 1
            seen[u] = low = time
            kids = 0
            for v in g[u]:
                if v == omit or v == parent:
                    continue
                if seen[v]:
                    low = min(low, seen[v])
                else:
                    kids += 1
                    back = dfs(v, u)
                    assert parent == -1 or back < seen[u]
                    low = min(low, back)
            assert parent != -1 or kids <= 1
            return low
        dfs(int(omit == 0), -1)
        assert time == n-(omit >= 0)


def read(g, ids, d=3):
    # All three entries and all eligible starts. Check equality to the
    # constructor metadata only after reading each point.
    votes = 0
    for i, row in enumerate(ids):
        for t in PORT:
            z, = g[row[t]] - set(row)
            assert designate(g, t, row[t], z) == row
        for u in GOOD[:12-i % 2]:
            assert designate(g, u, row[u]) == row
            votes += 1
        if i % (4*d) == 0:
            x = row[GOOD[0]]
            assert [t for t in GOOD if designate(g, t, x)] == [GOOD[0]]
    assert 2*votes == len(g)
    return votes


if __name__ == "__main__":
    assert seam(grid(1), 1)
    assert not seam(grid(2, 4, True), 2)
    bad, _, _ = core(2, sheets=4, twist=True)
    no_separator(bad)
    print("twisted seam rejected on pair-connected core", len(bad), flush=True)
    for s in [1, 2, 3]:
        assert seam(grid(s), s)
        base, ends, turns = core(s)
        assert euler(base, turns) == len(base)//2+2
        assert deletions(base) == 1+len(base)*(len(base)+1)//2
        g, rot, ids = expand(ends, turns)
        assert len(g) == 552*s*s
        f = euler(g, rot)
        no_separator(g)
        print("side, cubic vertices, faces", s, len(g), f, flush=True)
        if s <= 2:
            print("point checks, eligible votes", 3*len(ids), read(g, ids), flush=True)
