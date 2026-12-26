"""Exact-edge graphs. Vertices are numbered locally on the two shores."""
from math import isqrt


def layout(e):
    """Yield the nonempty (state count, word length, torus side) blocks."""
    for s in range(1, e.bit_length()):
        for h in range(e.bit_length() - s):
            c = s * (5 * s * 9**h - 4)
            z = isqrt((e >> (s + h + 1)) // c)
            if z:
                yield s, h, z


def move(w, h, z, x, y):
    # Low digit acts first. 0 is the identity, 1..4 the forward maps,
    # 5..8 their respective inverses.
    for _ in range(h):
        w, digit = divmod(w, 9)
        if digit:
            direction, step = divmod(digit - 1, 4)
            sign = 1 - 2 * direction
            if step < 2:
                x = (x + sign * (y + step)) % z
            else:
                y = (y + sign * (x + step - 2)) % z
    return x, y


def image(s, h, z, u, color):
    word, shift = divmod(color, s)
    point, state = divmod(u, s)
    x, y = move(word, h, z, *divmod(point, z))
    return (x * z + y) * s + (state + shift) % s


def counts(s, h, z):
    """Pairs of vertices and edges in the split graph."""
    colors = s * 9**h
    return (2 * colors - 1) * s * z**2, (5 * colors - 4) * s * z**2


def split_edges(s, h, z):
    colors = s * 9**h
    step = 2 * colors - 1
    for u in range(s * z**2):
        base = u * step
        for c in range(colors):
            yield base + c, image(s, h, z, u, c) * step + c
        for j in range(colors - 1):
            link = base + colors + j
            for port in (base + j, base + j + 1):
                yield link, port
                yield port, link


def seed_pairs(e):
    pairs = 0
    left = e
    for params in layout(e):
        v, k = counts(*params)
        left -= k
        pairs += v
    assert left >= 0
    return pairs + left


def seed_edges(e):
    offset = 0
    left = e
    for params in layout(e):
        v, k = counts(*params)
        for x, y in split_edges(*params):
            yield offset + x, offset + y
        offset += v
        left -= k
    assert left >= 0
    for j in range(offset, offset + left):
        yield j, j


def core_edges(e, copies):
    pairs = seed_pairs(e)
    for j in range(copies):
        for x, y in seed_edges(e):
            yield j * pairs + x, j * pairs + y
