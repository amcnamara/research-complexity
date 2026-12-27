"""Local decoding of two permutations, plus independent rectangle generation."""
from collections import Counter
from itertools import permutations, product


def require(ok):
    if not ok:
        raise ValueError("not a permitted local view")


def encode(w, h):
    """Cyclically order each clipped block, with row-major point numbers."""
    assert w > 0 and h > 0
    bits = [((x % w) % 2, (x // w) % 2) for x in range(w*h)]
    pair = []
    for a in (0, 1):
        p = [None]*(w*h)
        for x in range(-a, w, 2):
            for y in range(-a, h, 2):
                corners = ((x, y), (x+1, y), (x+1, y+1), (x, y+1))
                order = [j*w+i for i, j in corners if 0 <= i < w and 0 <= j < h]
                for r, s in zip(order, order[1:]+order[:1]):
                    assert p[r] is None
                    p[r] = s
        assert sorted(p) == list(range(w*h))
        pair.append(p)
    return bits, pair


def inverse(p):
    result = [None]*len(p)
    for i, x in enumerate(p):
        result[x] = i
    return result


def physical(pair):
    p, q = pair
    return list(zip(p, inverse(p), q, inverse(q)))


def recover(root, neighbors, parity):
    """Return L, R, D, U using only equalities and two label bits."""
    bits = parity(root)
    out = [None]*4
    for i, dest in enumerate(neighbors):
        if dest == root:
            continue
        x, y = parity(dest)
        require((x != bits[0]) != (y != bits[1]))
        axis = int(x == bits[0])
        direction = 2*axis + int(bits[axis] == i//2)
        require(out[direction] in (None, dest))
        out[direction] = dest
    return tuple(out)


def check_geometry(root, moves):
    """The partial-step rule on all four perpendicular pairs."""
    around = moves(root)
    for i in (0, 1):
        for j in (2, 3):
            a, b = around[i], around[j]
            if a is not None:
                require((moves(a)[j] is None) == (b is None))
            if b is not None:
                require((moves(b)[i] is None) == (a is None))
            if a is not None and b is not None:
                require(moves(a)[j] == moves(b)[i])


def read(bits, pair):
    raw = physical(pair)
    moves = [recover(i, ns, bits.__getitem__) for i, ns in enumerate(raw)]
    for i, (ns, steps) in enumerate(zip(raw, moves)):
        assert set(ns) - {i} == set(steps) - {None}
        for d, j in enumerate(steps):
            if j is not None:
                assert moves[j][d ^ 1] == i
    return moves


def rectangles():
    stats = Counter()
    for w, h in product(range(1, 19), repeat=2):
        bits, pair = encode(w, h)
        for flip in product((False, True), repeat=2):
            pp = [inverse(p) if reverse else p for reverse, p in zip(flip, pair)]
            moves = read(bits, pp)
            for i, step in enumerate(moves):
                y, x = divmod(i, w)
                assert step == (i-1 if x else None, i+1 if x+1 < w else None,
                                i-w if y else None, i+w if y+1 < h else None)
                check_geometry(i, moves.__getitem__)
            stats["rectangles with orientations"] += 1
            stats["points"] += w*h
        p, q = pair
        if any(p[q[x]] != q[p[x]] for x in range(w*h)):
            stats["noncommuting pairs"] += 1
    assert all(p == [0] for p in encode(1, 1)[1])
    p, q = encode(3, 3)[1]
    bad = [(i, p[q[i]], q[p[i]]) for i in range(9) if p[q[i]] != q[p[i]]]
    assert bad
    print(dict(stats), "first 3x3 commutation failure", bad[0])


def exhaustive():
    stats = Counter()
    for n in range(1, 5):
        for pair in product(permutations(range(n)), repeat=2):
            for bits in product(tuple(product(range(2), repeat=2)), repeat=n):
                stats["all"] += 1
                try:
                    steps = read(bits, pair)
                    stats["decoded"] += 1
                    for i in range(n):
                        check_geometry(i, steps.__getitem__)
                    stats["geometry"] += 1
                except ValueError:
                    continue
    print(dict(stats))


def seam():
    # Both permutations are total, second permutation initially fixes each cell.
    bits, (p, q) = encode(2, 2)
    assert q == list(range(4))
    double = [p+[i+4 for i in p], list(range(8))]
    for row in (0, 2):
        a, b = row+1, row+4
        double[1][a], double[1][b] = b, a
    joined = read(bits*2, double)
    for i in range(8):
        check_geometry(i, joined.__getitem__)
    order = [0, 1, 4, 5, 2, 3, 6, 7]
    expected = read(*encode(4, 2))
    assert [joined[x] for x in order] == [
        tuple(None if t is None else order[t] for t in ns) for ns in expected]
    # One transposition only. Vertical availability must now disagree.
    double[1][3], double[1][6] = 3, 6
    bent = read(bits*2, double)
    try:
        for i in range(8):
            check_geometry(i, bent.__getitem__)
    except ValueError:
        print("full seam gives 4x2, single seam fails geometry")
        return
    raise AssertionError("broken seam accepted")


if __name__ == "__main__":
    rectangles()
    exhaustive()
    seam()
