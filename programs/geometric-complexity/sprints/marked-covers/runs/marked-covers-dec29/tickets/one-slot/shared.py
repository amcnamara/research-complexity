"""One word for every selected order and nonzero residue. Ports start at one."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "short-witness"))
from blocks import (as_commutator, conjugator, cross, frame, inv, lift, mul, pairs,
                    port, power, propagate, reverse, sample, split, star_data,
                    stock, triple_access)
from orders import orders
from witness import transitive


def cases(k):
    assert k >= 6
    return [(r, j) for _, r in orders(k) for j in range(1, r)]


def layout(k, m):
    seam = 7 + 4*m*(k-2)
    return seam, 8 + 8*m*(k-2)


def labels(k, rows, i):
    """Initial top of the middle power, read in case i."""
    x, z = sample(k, rows[i][0])
    diag = []
    for l in range(len(rows)):
        for a, b, _, _ in star_data(x):
            diag.extend((a, b) if i == l else (x, x))
    return pairs(inv(x), z, inv(x), *diag, inv(x), *([inv(x)] * len(diag)))


def reader(x, xp, offset):
    # Reuse the word for delta = x^-1 xp. Its formal 2,-5 stand
    # for the first two ports. The remaining indices read diagonal stars.
    build = triple_access(inv(x), inv(xp))

    def remap(s):
        if abs(s) == 2:
            return 1 if s > 0 else -1
        if abs(s) == 5:
            return 2 if s < 0 else -2
        assert abs(s) >= 7
        return s + (offset if s > 0 else -offset)

    return lambda triple: [remap(s) for s in build(triple)]


def instructions(k, rows):
    """(target, signed control, width), or (0, signed crossing, 0)."""
    seam, n = layout(k, len(rows))
    stride = 4*(k-2)

    def write(pos, g, read):
        for triple in split(g):
            for s in read(triple):
                yield pos, s, 1

    def raw(letters):
        for s in letters:
            yield 0, s, 0

    def controls(i):
        return lambda t: stock(t, seam+2-7+i*stride)

    track = []
    for i, (r, j) in enumerate(rows):
        assert 0 < j < r
        x, z = sample(k, r)
        h = mul(x, z)
        xp, zp = frame(x, power(h, j)), frame(z, power(h, j))
        assert x != xp
        track.append((x, z, h, xp, zp, j))
        read = reader(x, xp, i*stride)
        for l, (_, _, f, g) in enumerate(star_data(inv(x))):
            pos = seam+2+i*stride+4*l
            yield from write(pos, f, read)
            yield from write(pos+2, g, read)

    move = cross(3, 2, 2)
    yield from raw(move)
    for i, (_, _, h, _, _, j) in enumerate(track):
        yield from write(3, power(h, j), controls(i))

    for i, (x, z, h, xp, zp, j) in enumerate(track):
        read = controls(i)
        yield from write(3, conjugator(inv(xp), zp), read)
        yield from raw([-2]*(2*j))
        offset = seam+2-7+i*stride
        nest = [p for l in range(3, k+1) for u in [port(l)+offset]
                for p in (u+2, u+1, u+2)]
        yield from raw(nest)
        for triple in split(power(h, -j)):
            for s in as_commutator(k, triple):
                yield 4, (port(s)+offset)*(1 if s > 0 else -1), 2
        yield from raw(reverse(nest))
        yield from write(3, conjugator(z, inv(x)), read)
    yield from raw(reverse(move))

    for i, (x, z, _, _, _, _) in enumerate(track):
        read = controls(i)
        for pos, initial in [(1, inv(x)), (3, z), (5, inv(x))]:
            yield from write(pos, conjugator(initial, x), read)
        for l, (_, _, f, g) in enumerate(star_data(x)):
            pos = 7+i*stride+4*l
            yield from write(pos, inv(f), read)
            yield from write(pos+2, inv(g), read)
    yield from raw(range(seam, n))


def braid(k, rows):
    """Print the fixed word once, cancelling adjacent inverse crossings."""
    _, n = layout(k, len(rows))
    word = []
    raw = 0
    for pos, s, width in instructions(k, rows):
        letters = lift(pos, s, width) if pos else [s]
        assert len(letters) <= 4*n
        raw += len(letters)
        for letter in letters:
            if word and word[-1] == -letter:
                word.pop()
            else:
                word.append(letter)
    assert raw <= 160000*k*k*len(rows)**2
    return word, raw


def check(k, rows):
    w, raw = braid(k, rows)
    seam, n = layout(k, len(rows))
    print("degree, cases, ports, raw length, reduced length:",
          k, len(rows), n, raw, len(w), flush=True)
    for i, (r, j) in enumerate(rows):
        v = labels(k, rows, i)
        u = propagate(v, w)
        x, z = sample(k, r)
        assert v[:4] == pairs(inv(x), z)
        assert u == v[:seam-1] + pairs(*([x] * ((n-seam+1)//2)))
        assert transitive(u)
        second = propagate(propagate(v, [2]*(2*j)), w)
        moved = propagate(second, range(1, n))
        assert all(moved[t] == inv(moved[t+1]) for t in range(0, n, 2))
        assert propagate(u, reverse(w)) == v
    print("paired and shifted caps verified", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    check(6, cases(6))
    check(7, cases(7))
    check(10, [(3, 1), (7, 5), (8, 4), (9, 3)])
