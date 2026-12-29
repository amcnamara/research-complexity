"""Audit all faces, incidences and mutual answers of the synthetic controls."""

from collections import Counter, defaultdict
from itertools import product

SOURCE = 0
CUT = 4
WIDTH = 8
PATCH = (6, 2)


def labels(route, slots):
    # The rest of the rectangle is labelled 2.
    table = {(3, 0): 0, (4, 0): 1, (4, 1): 0 if route else 2,
             (6, 2): 0, (7, 3): 1}
    for j, kind in enumerate(slots, 1):
        lo, hi = {0: (0, 1), 1: (1, 0), None: (2, 0)}[kind]
        table[4, 3*j] = lo
        table[4, 3*j+1] = hi
    return table


def triangles(height, flipped):
    for y in range(height):
        for x in range(WIDTH):
            a, b = (x, y), (x+1, y)
            c, d = (x+1, y+1), (x, y+1)
            pair = ((a, b, c), (a, c, d))
            if not flipped and (x, y) == PATCH:
                pair = ((a, b, d), (b, c, d))
            for t, face in enumerate(pair):
                yield 1 + 2*(WIDTH*y+x) + t, (x, y, t), face


def audit(height, table, flipped):
    """Independently compare signed faces, boundary sums and exact endpoints."""
    edges = defaultdict(list)
    addresses, sides, signs = {}, {}, {}
    for v, addr, face in triangles(height, flipped):
        addresses[v] = addr
        sides[v] = int(addr[0] >= CUT)
        a, b, c = face
        assert ((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])) == 1
        word = tuple(table.get(p, 2) for p in face)
        if len(set(word)) == 3:
            signs[v] = 1 if word in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
        for p, q in zip(face, (b, c, a)):
            edges[tuple(sorted((p, q)))].append((v, p, q))

    size = 1 << (2*WIDTH*height).bit_length()
    succ, pred = list(range(size)), list(range(size))
    perimeter = {}
    degree = [0, 0]
    for edge, incident in edges.items():
        if len(incident) == 1:
            _, p, q = incident[0]
            assert p[0] == q[0] in (0, WIDTH) or p[1] == q[1] in (0, height)
            perimeter[p, q] = table.get(p, 2), table.get(q, 2)
        else:
            (_, p, q), (_, u, w) = incident
            assert (p, q) == (w, u)
        if {table.get(p, 2), table.get(q, 2)} != {0, 1}:
            continue
        outgoing, incoming = [], []
        for v, p, q in incident:
            plus = table[p] == 0
            (incoming if plus else outgoing).append(v)
            if len(incident) == 1 or edge[0][0] == edge[1][0] == CUT:
                degree[sides[v]] += 1 if plus else -1
        if len(incident) == 1:
            assert (p, q) == ((3, 0), (4, 0))
            outgoing.append(SOURCE)
        (u,), (v,) = outgoing, incoming
        assert succ[u] == u and pred[v] == v and u != v
        succ[u], pred[v] = v, u

    assert len(perimeter) == 2*(WIDTH+height)
    assert pred[0] == 0 != succ[0] and pred[succ[0]] == 0
    mutual = {(v, succ[v]) for v in range(size)
              if v != succ[v] and pred[succ[v]] == v}
    assert mutual == {(pred[v], v) for v in range(size) if pred[v] != v}
    answers = {}
    for v in range(1, size):
        out_ok, in_ok = pred[succ[v]] == v, succ[pred[v]] == v
        assert (not out_ok or not in_ok) == (v in signs)
        if out_ok != in_ok:
            assert signs[v] == int(in_ok) - int(out_ok)
            answers[addresses[v]] = sides[v], signs[v]
    assert len(answers) == len(signs)
    assert sum(degree) == 1
    assert degree == [sum(s for side, s in answers.values() if side == i)
                      for i in (0, 1)]
    return perimeter, degree, answers, {(addresses.get(u), addresses[v]) for u, v in mutual}


def check_pair(route, slots):
    h = 3*len(slots)+3
    table = labels(route, slots)
    left, right = (3, 0, 0), (4, 0, 1)
    wanted = {right: (1, 1)} if route else {left: (0, 1)}
    arcs = {(None, left)}
    if route:
        arcs.add((left, right))
    for j, kind in enumerate(slots, 1):
        if kind is None:
            continue
        a, b = (3, 3*j, 0), (4, 3*j, 1)
        wanted[a], wanted[b] = (0, 1-2*kind), (1, 2*kind-1)
        arcs.add((a, b) if kind else (b, a))

    before, after = (audit(h, table, flip) for flip in (False, True))
    d = route + slots.count(1) - slots.count(0)
    assert before[:2] == after[:2] and before[1] == [1-d, d]
    assert before[2:] == (wanted, arcs)
    low, high = (6, 2, 0), (6, 2, 1)
    assert after[2:] == (wanted | {low: (1, -1), high: (1, 1)}, arcs | {(low, high)})

    for i, (_, _, answers, _) in enumerate((before, after)):
        votes = [side ^ (sign < 0) for side, sign in answers.values()]
        wrong = sum(v != (d > 0) for v in votes)
        assert votes.count(1) - votes.count(0) == 2*d - 1
        assert 2*wrong == len(answers) - abs(2*d - 1)
        assert (wrong == 0) == (not i and all(s in (None, route) for s in slots))
        assert (wrong == 0) == all(
            len({s for side, s in answers.values() if side == r}) <= 1 for r in (0, 1))
    return len(wanted)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    totals = Counter()
    for m in range(1, 6):
        for route in (0, 1):
            for slots in product((None, 0, 1), repeat=m):
                n = check_pair(route, slots)
                totals["pairs"] += 1
                totals["answers"] += 2*n+2
                if all(s in (None, route) for s in slots):
                    totals[f"unanimous before, bit {route}"] += 1
        base = labels(0, [None]*m)
        for j in range(m):
            one = [None]*m
            one[j] = 1
            alt = labels(0, one)
            assert {p for p in base if base[p] != alt[p]} == {(4, 3*j+3)}
    print(dict(totals))


if __name__ == "__main__":
    main()
