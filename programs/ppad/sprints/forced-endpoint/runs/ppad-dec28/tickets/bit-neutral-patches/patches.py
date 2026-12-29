"""Finite incidence audit for the neutral pair at every tested scale. Run with Python 3.12 or later."""

from collections import Counter, defaultdict
from itertools import permutations, product


def rim(w, h):
    """Vertices in counterclockwise order, starting at the southwest corner."""
    return ([(x, 0) for x in range(w)] + [(w, y) for y in range(h)]
            + [(w-x, h) for x in range(w)] + [(0, h-y) for y in range(h)])


def rectangle(w, h, incoming, outgoing=None):
    """Each specified edge is given in counterclockwise traversal order."""
    border = rim(w, h)
    lab = dict.fromkeys(border, 2)
    for edge, word in ((incoming, (0, 1)), (outgoing, (1, 0))):
        if edge is not None:
            a, b = edge
            assert border[(border.index(a)+1) % len(border)] == b
            assert lab[a] == lab[b] == 2
            lab[a], lab[b] = word
    if outgoing is None:
        return {p: lab.get(p, 2) for p in product(range(w+1), range(h+1))}

    # Carry the last port label around the rim, then copy to the inner ring.
    filled = {}
    last = 0
    for p in border * 2:
        if lab[p] != 2:
            last = lab[p]
        filled[p] = last
    for x, y in product(range(1, w), range(1, h)):
        near = [p for p in ((x, y-1), (x+1, y), (x, y+1), (x-1, y))
                if p in filled]
        choices = {filled[p] for p in near}
        assert len(choices) <= 1
        lab[x, y] = next(iter(choices), 0)
    return lab


SOUTH = (0, -1)
PORT = {SOUTH: ((2, 0), (3, 0)), (1, 0): ((6, 2), (6, 3)),
        (0, 1): ((3, 6), (2, 6)), (-1, 0): ((0, 3), (0, 2))}


def tile(prev, nxt):
    return rectangle(6, 6, PORT.get(prev), PORT.get(nxt))


def states(n, path):
    """None on unused vertices. Occupied vertices know their incident edges."""
    assert path[0] == (n-1, 0) and len(set(path)) == len(path)
    result = dict.fromkeys(product(range(2*n), range(n)), (None, None))
    for i, (x, y) in enumerate(path):
        assert (x, y) in result
        prev = (path[i-1][0]-x, path[i-1][1]-y) if i else SOUTH
        nxt = None
        if i+1 < len(path):
            nxt = (path[i+1][0]-x, path[i+1][1]-y)
            assert nxt in PORT and nxt != prev
        assert prev in PORT
        result[x, y] = prev, nxt
    return result


def embed(s, w, n, path):
    """Place three images of one path on an all-SW-to-NE triangulation."""
    length = 6*n
    assert w % s == 0 and w >= 2*s and 6*length % s == 0 and 6*length <= w
    assert path[-1][0] in (n-1, n)
    board = {}

    def put(x, y, c):
        assert 0 <= x <= 2*w and 0 <= y <= w
        existing = board.setdefault((x, y), c)
        assert existing == c

    inlet = rectangle(2*length, length,
                      ((length-1, 0), (length, 0)),
                      ((length-3, length), (length-4, length)))
    for (i, j), c in inlet.items():
        put(w-length+i, j, c)
    # The joining strip receives from the top and sends downwards.
    link = rectangle(2*length, length,
                     ((length+4, length), (length+3, length)),
                     ((length-4, 0), (length-3, 0)))
    for (x, y), c in link.items():
        put(w-length+x, 3*length+y, c)

    for (i, j), st in states(n, path).items():
        for (u, v), c in tile(*st).items():
            x, y = w-length+6*i+u, 6*j+v
            put(x, length+y, c)
            put(x, 3*length-y, 1-c if c != 2 else 2)
            put(2*w-x, 4*length+y, c)

    px, py = w+6*length-s//2+2, 3*length+2
    put(px, py, 0)
    put(px+1, py+1, 1)
    return board, (px, py)


def faces(w, h, reflected=False):
    for x in range(w):
        for y in range(h):
            a, b, c, d = (x, y), (x+1, y), (x+1, y+1), (x, y+1)
            pair = ((a, b, d), (b, c, d)) if reflected else ((a, b, c), (a, c, d))
            for i, corners in enumerate(pair):
                yield (x, y, i), corners


def sign(word):
    if len(set(word)) < 3:
        return 0
    return 1 if (word[1]-word[0]) % 3 == 1 else -1


def flux(labels, pts):
    words = [labels.get(p, 2) for p in pts]
    pairs = list(zip(words, words[1:] + words[:1]))
    return pairs.count((0, 1)) - pairs.count((1, 0))


def check_tiles():
    cases = [(None, None)] + [(p, None) for p in PORT] + list(permutations(PORT, 2))
    for prev, nxt in cases:
        labels = tile(prev, nxt)
        for reflected in (False, True):
            full = [sg for _, corners in faces(6, 6, reflected)
                    if (sg := sign(tuple(labels[p] for p in corners)))]
            assert full == ([1] if prev and not nxt else [])
    print(len(cases), "tile states checked on both diagonals")


def observe(labels, s, w, cell):
    """Clip successive rings of whole boxes. Charge repeated reads too."""
    i, j = (coord//s for coord in cell)
    t = w//s
    side = int(i >= t)
    reads = 0
    r = 0
    while True:
        x0 = s * max(i-r, side*t)
        x1 = s * min(i+r+1, (side+1)*t)
        y0 = s * max(0, j-r)
        y1 = s * min(t, j+r+1)
        perimeter = [(x+x0, y+y0) for x, y in rim(x1-x0, y1-y0)]
        reads += len(perimeter)
        net = flux(labels, perimeter)
        if net:
            return side ^ int(net < 0), reads
        if r >= t-1:
            return 1-side, reads
        r = 2*r+1


def audit(s, w, n, path):
    labels, (px, py) = embed(s, w, n, path)
    b = int(path[-1][0] >= n)
    assert {p: labels.get(p, 2) for p in rim(2*w, w) if labels.get(p, 2) != 2} == {
        (w-1, 0): 0, (w, 0): 1}
    # Build the directed graph from all oriented 01 incidences.
    incident, full = defaultdict(list), {}
    for face, corners in faces(2*w, w):
        word = tuple(labels.get(p, 2) for p in corners)
        if sg := sign(word):
            full[face] = sg
        for i in range(3):
            if {word[i-1], word[i]} == {0, 1}:
                edge = tuple(sorted((corners[i-1], corners[i])))
                incident[edge].append((word[i], face))
    source = (-1, -1, -1)
    incident[((w-1, 0), (w, 0))].append((0, source))
    succ, pred = {}, {}
    for ends in incident.values():
        (lo, u), (hi, v) = sorted(ends)
        assert (lo, hi) == (0, 1) and u not in succ and v not in pred
        succ[u], pred[v] = v, u
    assert source in succ and source not in pred
    observed = {v: int(v in pred) - int(v in succ)
                for v in (succ.keys() ^ pred.keys()) - {source}}
    assert observed == full and len(full) == 5
    first, second = (px, py, 0), (px, py, 1)
    assert (full[first], full[second], succ[first]) == (-1, 1, second)
    assert Counter((int(x >= w), sg) for (x, y, i), sg in full.items()
                   if (x, y) != (px, py)) == Counter({(b, 1): 2, (1-b, -1): 1})
    boxes = defaultdict(list)
    for (x, y, i), sg in full.items():
        boxes[x//s, y//s].append(sg)
    degree = 0
    neutral = []
    for (i, j), charges in boxes.items():
        net = flux(labels, [(x+i*s, y+j*s) for x, y in rim(s, s)])
        assert net == sum(charges)
        side = int(i*s >= w)
        degree += side * net
        if net:
            assert (side ^ int(net < 0)) == b
        else:
            neutral.append((i, j))
    assert degree == 3*b-1 == -flux(labels, [(w, y) for y in range(w+1)])
    assert neutral == ([] if 36*n == s else [(px//s, py//s)])
    charged = [box for box in boxes if sum(boxes[box])]
    for x, y, _ in full:
        cost_radius = min(max(abs(x//s-i), abs(y//s-j)) for i, j in charged
                          if (x >= w) == (i*s >= w))
        assert cost_radius == (36*n//s-1 if (x, y) == (px, py) else 0)
        answer, probes = observe(labels, s, w, (x, y))
        assert answer == b and probes <= 32*s*(cost_radius+1)
    return {(x, y): c for (x, y), c in labels.items()
            if c != 2 and max(abs(x-px), abs(y-py)) <= 12*n}


def main():
    if not __debug__:
        raise RuntimeError("Use assertions")
    check_tiles()
    runs = 0
    for m, t in [(1, 2), (1, 3), (2, 2), (1, 6)]:
        s, w = 36*m, 36*m*t
        for n in range(m, m*t+1, m):
            # Several straight, turning and adjacent parallel path segments.
            start = (n-1, 0)
            paths = [[start], [start, (n, 0)]]
            if n > 1:
                paths += [[start, (n, 0), (n, 1), (n-1, 1)],
                          [start, (n-1, 1), (n, 1), (n, 0)]]
            views = [audit(s, w, n, p) for p in paths]
            assert all(view == views[0] and len(view) == 2 for view in views)
            runs += len(paths)
    print(runs, "complete grids,", 5*runs, "answers, matching pair neighborhoods")


if __name__ == "__main__":
    main()
