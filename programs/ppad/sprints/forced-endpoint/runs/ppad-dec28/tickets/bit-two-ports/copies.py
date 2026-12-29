"""Finite checks for copies.md. Enumeration occurs only in audit().
Run with python3 -B copies.py. Addresses within a box run counterclockwise.
"""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
from runpy import run_path


# Pinned in copies.md. Used only for the ordinary turn in a synthetic board.
tiles = run_path(str(Path(__file__).resolve().parents[1]/"bit-succinct-seam"/"routing.py"))
S = 36
DELTA = ((0, -1), (1, 0), (0, 1), (-1, 0))
ROOT = "exterior"
INLET = S-1


def first_square(x, y):
    """Special inlet tile with a single bottom port, a top exit, and no east port."""
    if y == 0:
        return {S-1: 0, S: 1}.get(x, 2)
    if x == S:
        return 1 if y <= 2 else 2
    if y == S:
        return {S//2-1: 0, S//2: 1}.get(x, 2)
    if x == 0:
        return 2
    return int((x == S-1 and y >= 2) or (y == S-1 and x >= S//2))


def board(t, traverse, extra, arcs):
    """Sparse dictionary with implicit background 2."""
    w = t*S
    labels = {(w-1, 0): 0, (w, 0): 1}
    if traverse:
        turn = tiles["ordinary"](S, tiles["sides"](0, 1))
        for x, y in product(range(S+1), repeat=2):
            labels[w-S+x, y] = first_square(x, y)
            v = turn[x, y]
            assert y or v == first_square(x, S)
            labels[w-S+x, S+y] = v
    for y, label in extra:
        labels[w, y] = label
        labels[w, y+1] = 1-label
    for i, j in arcs:
        for dx, dy in product(range(9, 16), repeat=2):
            labels[i*S+dx, j*S+dy] = 2
        labels[i*S+11, j*S+11] = 0
        labels[i*S+12, j*S+12] = 1
    for (x, y), v in labels.items():
        assert 0 <= x <= 2*w and 0 <= y <= w
        if x in (0, 2*w) or y in (0, w):
            assert v == {(w-1, 0): 0, (w, 0): 1}.get((x, y), 2)
    return labels


def rim(k):
    d, u = divmod(k, S)
    return ((u, 0), (S, u), (S-u, S), (0, S-u))[d]


def incident(k):
    d, u = divmod(k, S)
    return ((u, 0, 0), (S-1, u, 0), (S-1-u, S-1, 1), (0, S-1-u, 1))[d]


def corners(tri):
    x, y, up = tri
    a, b, c, d = (x, y), (x+1, y), (x+1, y+1), (x, y+1)
    return (a, c, d) if up else (a, b, c)


def adjacent(tri, k):
    x, y, up = tri
    d = ((0, 1, None), (None, 2, 3))[up][k]
    if d is None:
        return x, y, 1-up
    dx, dy = DELTA[d]
    if 0 <= x+dx < S and 0 <= y+dy < S:
        return x+dx, y+dy, 1-up
    return d*S+(x, y, S-1-x, S-1-y)[d]


def sign(a, b):
    return int((a, b) == (0, 1))-int((a, b) == (1, 0))


def pointers(node, t, labels, cap=2):
    """Return predecessor, successor, labelled bit and number of vertex reads.
    Site codes in this test are legal triangle addresses or rim indices.
    Noncanonical tags, unsupported tags and absent ports loop.
    """
    if node == ROOT:
        return ROOT, ((t-1, 0), (INLET,), INLET), 0, 0
    box, tag, site = node
    i, j = box
    reads = 0

    def read(pt):
        nonlocal reads
        reads += 1
        return labels.get((i*S+pt[0], j*S+pt[1]), 2)

    def port(p):
        return sign(read(rim(p)), read(rim((p+1) % (4*S))))

    if not (1 <= len(tag) <= cap and tuple(sorted(set(tag))) == tag
            and 0 <= tag[0] and tag[-1] < 4*S):
        return node, node, 0, reads
    directions = [port(p) for p in tag]
    if not all(directions):
        return node, node, 0, reads
    vote = int(i >= t) ^ int(directions[0] < 0)
    rev = int(len(tag) % 2 == 0)
    ptr = [node, node]
    if isinstance(site, int):
        sg = port(site)
        if not sg:
            return node, node, 0, reads
        core = int(sg > 0) ^ rev
        ptr[core] = box, tag, incident(site)
        if tag == (site,):
            if (box, site) == ((t-1, 0), INLET):
                mate = ROOT
            else:
                side, u = divmod(site, S)
                dx, dy = DELTA[side]
                other = ((side+2) % 4)*S + (S-1-u)
                mate = (i+dx, j+dy), (other,), other
        else:
            new = tuple(sorted(set(tag) ^ {site}))
            assert 1 <= len(new) <= cap
            mate = box, new, site
        ptr[1-core] = mate
    else:
        v = tuple(map(read, corners(site)))
        for k in range(3):
            sg = sign(v[k], v[(k+1) % 3])
            if sg:
                direction = int(sg < 0) ^ rev
                assert ptr[direction] == node
                ptr[direction] = box, tag, adjacent(site, k)
    return *ptr, vote, reads


def audit(t, traverse, extra, arcs, cap=2, radius=0):
    labels = board(t, traverse, extra, arcs)
    ptr = {ROOT: pointers(ROOT, t, labels, cap)}
    faces, charges, expected = {}, {}, {}
    counts = Counter()
    for box in product(range(2*t), range(t)):
        i, j = box

        def read(pt):
            return labels.get((i*S+pt[0], j*S+pt[1]), 2)

        border = tiles["rim"](0, 0, S, S)
        ports = {k: sg for k, p in enumerate(border)
                 if (sg := sign(read(p), read(border[(k+1) % (4*S)])))}
        assert len(ports) <= cap
        full = {}
        for tri in product(range(S), range(S), range(2)):
            a, b, c = map(read, corners(tri))
            if len({a, b, c}) == 3:
                full[tri] = 1 if (b-a) % 3 == 1 else -1
        charges[box] = sum(full.values())
        assert charges[box] == sum(ports.values())
        if full:
            faces[box] = full
            assert ports
            counts["faces"] += len(full)
            counts["occupied_"+str(len(ports))] += 1
        if len(ports) == 2 and not full:
            counts["neutral_pass"] += 1

        for k in range(1, len(ports)+1):
            for tag in combinations(ports, k):
                for site in product(range(S), range(S), range(2)):
                    node = box, tag, site
                    ptr[node] = pointers(node, t, labels, cap)
                    if site in full:
                        expected[node] = full[site] * (1 if k % 2 else -1)
                for p in ports:
                    node = box, tag, p
                    ptr[node] = pointers(node, t, labels, cap)
                    if tag != (p,):
                        counts["toggle_stubs"] += 1
                absent = next(p for p in range(4*S) if p not in ports)
                for bad in [(box, tag, absent), (box, (absent,), tag[0]),
                            (box, tag*2, tag[0]), (box, (-1,), tag[0])]:
                    assert pointers(bad, t, labels, cap)[:2] == (bad, bad)
                    counts["loop_tests"] += 1

    for box in faces:
        assert any(c and (b[0] >= t) == (box[0] >= t) and
                   max(abs(b[0]-box[0]), abs(b[1]-box[1])) <= radius
                   for b, c in charges.items())
    for half in (False, True):
        assert len({c > 0 for (x, _), c in charges.items() if c and (x >= t) == half}) <= 1
    assert sum(charges.values()) == 1
    d = sum(c for (x, _), c in charges.items() if x >= t)
    assert ptr[ROOT][0] == ROOT != ptr[ROOT][1] and ptr[ptr[ROOT][1]][0] == ROOT

    actual, net = {}, Counter()
    for node, (prev, nxt, label, reads) in ptr.items():
        assert reads <= 2*cap+3
        assert prev == node or ptr[prev][1] == node
        assert nxt == node or ptr[nxt][0] == node
        incoming = ptr[prev][1] == node
        outgoing = ptr[nxt][0] == node
        if node == ROOT or incoming == outgoing:
            continue
        box, tag, site = node
        actual[node] = int(incoming)-int(outgoing)
        net[box, site] += actual[node]
        if label != (d > 0):
            counts["wrong"] += 1
        if ((box[0] >= t) ^ outgoing) != (d > 0):
            counts["wrong_direction"] += 1
    assert actual == expected
    assert net == {(b, x): v for b, xs in faces.items() for x, v in xs.items()}
    counts.update(sites=len(ptr), answers=len(actual))
    return d, counts


def check():
    valid = Counter()
    for arcs in (False, True):
        for traverse, extra, d in (
            (False, [], 0), (False, [(6, 0)], -1),
            (True, [], 1), (True, [(2*S+6, 1), (2*S+10, 1)], 3),
        ):
            locations = []
            if arcs:
                locations.append((3, 1) if traverse else (2, 0))
                if d == 3:
                    locations.extend([(2, 2), (3, 2)])
                if d == -1:
                    locations.append((3, 0))
            value, counts = audit(3, traverse, extra, locations)
            assert value == d and not counts["wrong"]
            valid.update(counts)
    assert all(valid[k] for k in ["occupied_1", "occupied_2", "neutral_pass",
                                  "wrong_direction", "toggle_stubs"])
    print("8 promised boards", dict(valid))
    # An extra occupied box with three agreeing ports still works.
    d, pure = audit(3, True, [(2*S+j, 1) for j in (6, 10, 14)], [], cap=3)
    assert d == 4 and pure["occupied_3"] == 2 and not pure["wrong"]
    print("3 agreeing ports", dict(pure))
    # Dropping either hypothesis gives actual conflicting votes.
    d, mixed = audit(3, False, [(6, 1), (10, 1)], [], cap=3)
    assert d == 2 and 0 < mixed["wrong"] < mixed["answers"]
    d, neutral = audit(3, True, [(2*S+6, 1)], [(2, 1)], radius=1)
    assert d == 2 and 0 < neutral["wrong"] < neutral["answers"]
    print("wrong votes / all answers outside promise, cap 3 and radius 1 respectively",
          (mixed["wrong"], mixed["answers"]), (neutral["wrong"], neutral["answers"]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    check()
