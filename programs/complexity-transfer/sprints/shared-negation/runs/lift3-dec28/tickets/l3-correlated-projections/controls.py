"""Finite controls for the projection arguments. No host routing is simulated."""
from itertools import combinations, product
from math import prod


def bit(a, x):
    return (a & x).bit_count() & 1


def affine(n):
    """Exhaust all possible supports in the one-bit probability bound."""
    size = 1 << n
    for mask in range(1, 1 << size):
        pts = [x for x in range(size) if (mask >> x) & 1]
        const = sum(len({bit(a, x) for x in pts}) == 1 for a in range(1, size))
        assert const * len(pts) <= size - 1
    print("dimension", n, "nonempty supports", (1 << size) - 1)


def rows(n):
    return [(a, d) for a in range(1, 1 << n) for d in range(2)]


def val(f, z):
    return bit(f[0], z) ^ f[1]


def message(f, n):
    a, d = f
    return tuple(int((v == j)) for v in [d] + [(a >> i) & 1 for i in range(n)]
                 for j in range(2))


def histories(n):
    """A raw protocol for the test only. Detect distinct affine descriptions."""
    funcs = rows(n)
    data = {f: message(f, n) for f in funcs}

    def trace(f, g):
        x, y = data[f], data[g]
        # One private transmission per bit followed by a local right decision.
        return x + (int(any(v and y[i ^ 1] for i, v in enumerate(x))),)

    def drop(t, d):
        return next(i for i, (x, y) in enumerate(zip(t, d)) if x and not y)

    negatives = {f: trace(f, f) for f in funcs}
    assert not any(t[-1] for t in negatives.values())
    tests = 0
    slots = []
    for z in range(1 << n):
        ts = set()
        for f, g in product(funcs, repeat=2):
            if not val(f, z) and val(g, z):
                t = trace(f, g)
                assert t[-1]
                assert drop(t, negatives[f]) == len(t) - 1
                assert drop(t, negatives[g]) < len(t) - 1
                ts.add(t)
                tests += 1
        slots.append(sorted(ts))
    k = len(slots[0])
    assert all(len(l) == k for l in slots)
    s = len(slots[0][0])
    assert len(funcs) <= s ** (2 * k)
    # Exhaust every nonempty row subset and group columns by full restriction.
    for mask in range(1, 1 << (1 << n)):
        xs = [x for x in range(1 << n) if (mask >> x) & 1]
        eq = {}
        for f in funcs:
            key = tuple(val(f, x) for x in xs)
            eq[key] = 1 + eq.get(key, 0)
        assert len(xs) * max(eq.values()) <= 1 << n
    print("dimension", n, "opposite comparisons", tests, "histories per point", k)


def raw_blocks():
    """One table for all public markers and all additions at coefficients/pins."""
    # Two blocks of one bit, two overlapping rows. A coefficient cell always
    # contains 00 and each of 10,11 has its own raw permission. Pins likewise
    # have separate 0,1 permissions. Markers always allow 0.
    def choices(code):
        return [j for j in range(2) if code & (1 << j)]

    def table(mark, cells, pins):
        states = {(0, 0)}
        for i in range(2):
            possible = set()
            for x in range(2):
                if not (mark[i] & (1 << (1 - x))):
                    continue
                c = [choices(cells[2*i+j]) if x else [0] for j in range(2)]
                for (a, b), (s, t) in product(product(*c), states):
                    possible.add((s ^ a, t ^ b))
            states = possible
        return any(s in choices(pins[0]) and t in choices(pins[1]) for s, t in states)

    # Independently generate minimal enabling masks from complete row witnesses.
    minimal = set()
    for x, y, r, s, a, b, c, d in product(range(2), repeat=8):
        if (not x and (a or b)) or (not y and (c or d)):
            continue
        # r,s are the extra markers for the chosen values.
        mask = ((1 << (1-x)) | (r << x), (1 << (1-y)) | (s << y),
                x << a, x << b, y << c, y << d, 1 << (a ^ c), 1 << (b ^ d))
        minimal.add(sum(word << (2*i) for i, word in enumerate(mask)))
    closure = bytearray(1 << 16)
    for m in minimal:
        closure[m] = 1
    for i in range(16):
        for m in range(1 << 16):
            if m & (1 << i):
                closure[m] |= closure[m ^ (1 << i)]
    for m, answer in enumerate(closure):
        pieces = [(m >> (2*i)) & 3 for i in range(8)]
        assert table(pieces[:2], pieces[2:6], pieces[6:]) == answer
    print("raw marker masks", len(closure), "accept", sum(closure))


def dormant():
    """Check every odd selection at a degree-three terminal and its decoders."""
    digits = ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
    decode = ((0, 1, 0), (1, 1, 1), (2, 0, 0))
    checked = 0
    for live in digits:
        feasible = set()
        for choice in [live, (2, 2, 2)]:
            for masks in product((1, 2, 4, 7), repeat=3):
                checked += 1
                values = []
                for label, mask in zip(choice, masks):
                    coefficients = tuple((mask >> i) & 1 for i in range(3))
                    if coefficients != tuple(int(i == label) for i in range(3)):
                        break
                    active, value = [sum(c * row[j] for c, row in zip(coefficients, decode)) % 2
                                     for j in (1, 2)]
                    if not active:
                        break
                    values.append(value)
                else:
                    feasible.add(tuple(values))
        assert feasible == {live}
    print("terminal and decoder choices", checked)


def matching():
    """Exhaust the marked-edge distribution on the three-dimensional cube."""
    edges = [(u, v) for u, v in combinations(range(8), 2) if (u ^ v).bit_count() == 1]
    hood = [{j for j, e in enumerate(edges) if set(e) & set(f)} for f in edges]
    draws = []
    for m in range(1 << len(edges)):
        marks = {i for i in range(len(edges)) if (m >> i) & 1}
        kept = {i for i in marks if marks & hood[i] == {i}}
        assert all(kept & hood[i] == {i} for i in kept)
        draws.append(sum(1 << i for i in kept))
    cuts = 0
    for mask in range(256):
        if not 3 <= mask.bit_count() <= 5:
            continue
        cuts += 1
        cross = [i for i, (u, v) in enumerate(edges) if ((mask >> u) ^ (mask >> v)) & 1]
        packing = []
        for i in cross:
            if all(hood[i].isdisjoint(hood[j]) for j in packing):
                packing.append(i)
        assert packing
        marginal = {}
        for drawn in draws:
            word = tuple((drawn >> i) & 1 for i in packing)
            marginal[word] = 1 + marginal.get(word, 0)
        for pat in product(range(2), repeat=len(packing)):
            assert marginal[pat] * 32 ** len(pat) == len(draws) * prod(1 if v else 31 for v in pat)
        # Mix every two matching assignments and check precisely when all
        # transmitted endpoint digits agree. Interior edges always agree.
        out = sum(1 << i for i, (u, _) in enumerate(edges) if mask & (1 << u))
        inc = sum(1 << i for i, (_, v) in enumerate(edges) if mask & (1 << v))
        cut = sum(1 << i for i in cross)
        for x, y in product(set(draws), repeat=2):
            head, tail = (x & out) | (y & ~out), (x & inc) | (y & ~inc)
            assert (head == tail) == ((x & cut) == (y & cut))
    print("marked sets", len(draws), "distinct matchings", len(set(draws)), "cuts", cuts)


if __name__ == "__main__":
    affine(4)
    histories(3)
    raw_blocks()
    dormant()
    matching()
