"""Synthetic checks of the signed-triangle corollary.

Replay the local construction of arXiv:2609.23879v3, Section 4.1, on
ordered subdivisions. Use the discrete colouring; no continuous map.
"""
from itertools import product
from math import comb


def steps(start, stop):
    d = 1 if stop > start else -1
    return range(start, stop, d), d


def edges(arcs):
    horizontal, vertical = {}, {}
    for u, v in arcs:
        cols, dx = steps(3*u, 3*v)
        rows, dy = steps(3*u, 3*v)
        for x in cols:
            p = x, 3*u
            assert p not in horizontal
            horizontal[p] = dx, 0
        for y in rows:
            p = 3*v, y
            assert p not in vertical
            vertical[p] = 0, dy
    points = horizontal.keys() & vertical.keys()
    # An intersection of two outgoing edges must be a proper crossing.
    result = horizontal | vertical
    for x, y in points:
        dx, _ = horizontal[x, y]
        _, dy = vertical[x, y]
        del result[x, y]
        assert result[x-dx, y] == (dx, 0)
        assert result[x, y-dy] == (0, dy)
        result[x-dx, y] = 0, dy
        result[x-dx, y+dy] = dx, 0
        result[x, y-dy] = dx, 0
        result[x+dx, y-dy] = 0, dy
    assert len(result) == len(horizontal) + len(vertical)
    assert len({(x+dx, y+dy) for (x, y), (dx, dy) in result.items()}) == len(result)
    return result, len(points)


def faces(arcs, L):
    routed, crossings = edges(arcs)
    road, nearest = set(), {}
    for (i, j), (dx, dy) in routed.items():
        for k in range(3):
            x, y = 3*i+3+k*dx, 3*j+3+k*dy
            for a, b in ((x, y), (x+dx, y+dy)):
                road.add((a, b))
                for s, t in product((-1, 0, 1), repeat=2):
                    p = a+s, b+t
                    # Prefer a smaller squared distance, then a left turn.
                    cost = (s*s+t*t, -(dx*t-dy*s))
                    if p not in nearest or cost < nearest[p]:
                        nearest[p] = cost

    def colour(x, y):
        if x == 0:
            label = int(y > 3)
        elif x == 1:
            label = {3: 0, 4: 1}.get(y, 2)
        elif (x, y) == (2, 3) or (x, y) in road:
            label = 0
        elif nearest.get((x, y), (9, 0))[1] < 0:
            label = 1
        else:
            label = 2
        return (1, 0, 2)[label]

    side = 9*L
    assert max(max(p) for p in road) <= side-6
    # Every full face contains a vertex of original colour zero.
    zeros = road | {(0, y) for y in range(4)} | {(1, 3), (2, 3)}
    cells = {(x-a, y-b) for x, y in zeros for a, b in product((0, 1), repeat=2)
             if 0 <= x-a < side and 0 <= y-b < side}
    ans = {}
    for x, y in cells:
        a, b = colour(x, y), colour(x+1, y)
        c, d = colour(x, y+1), colour(x+1, y+1)
        for t, (p, q, s) in enumerate(((a, b, c), (d, c, b))):
            if len({p, q, s}) == 3:
                ans[x, y, t] = 1 if (q-p) % 3 == 1 else -1
    W = side//2
    seam = [colour(W, y) for y in range(side+1)]
    flow = sum(int((a, b) == (0, 1))-int((a, b) == (1, 0)) for a, b in zip(seam, seam[1:]))
    assert sum(ans.values()) == 1
    assert sum(s for (x, _, _), s in ans.items() if x >= W) == -flow
    return ans, crossings


def check(n, votes, reverse):
    # Here only 2n-1 independent pairs of alternative positions are needed.
    half = 1 << (2*n-1).bit_length()
    L = 8*half
    sinks = [i+1+half*votes[i] for i in range(n)]
    sources = [0] + [i+1+half*(1-votes[i]) for i in range(n, 2*n-1)]

    def rank(i):
        return 3*L//8+i if i else 0

    arcs = []
    for i, j in zip(sources, sinks[::-1] if reverse else sinks, strict=True):
        high, low = 3*L//4+i, 1+j
        arcs.extend(((rank(i), high), (high, low), (low, rank(j))))
    ans, count = faces(arcs, L)
    expected = {}
    for i in sinks+sources[1:]:
        a = 9*rank(i)+3
        if i in sinks:
            expected[a-1, a, 1] = 1
        else:
            expected[a-1, a, 0] = -1
    assert ans == expected, (arcs, ans, expected)
    right = sum(s for (x, _, _), s in ans.items() if x >= 9*L//2)
    assert right == sum(votes)-(n-1)
    return count


def main():
    cases = switches = 0
    for n in range(1, 4):
        for votes in product(range(2), repeat=2*n-1):
            for reverse in range(1+(n > 1)):
                switches += check(n, votes, reverse)
                cases += 1
    print(cases, "grids,", switches, "crossing switches")
    counts = 0
    for n in range(1, 65):
        for t in range(2*n-1):
            free = 2*n-1-t
            need = n-t//2
            assert 1 <= need <= free
            coefficient = sum((-1)**(free-k)*comb(free, k) for k in range(need, free+1))
            assert coefficient == (-1)**(free-need)*comb(free-1, need-1)
            counts += 1
    print(counts, "threshold coefficients including fixed witnesses")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
