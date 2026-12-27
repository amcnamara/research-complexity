"""Small deterministic checks of the order, flags and span count in layout.md."""

from collections import Counter
from itertools import product


def minimizer(word):
    ell = max(1, (len(word) - 1).bit_length())
    return min(range(len(word) - ell + 1), key=lambda j: word[j:j+ell])


def color(prefix, w):
    return minimizer(format(prefix, "0%db" % w))


def regions(m, width=None, w=None):
    d = (m-1).bit_length()
    w = w or max(1, d//3)
    width = width or 1 << (d//4)
    chunks = range((m+width-1)//width)
    prefix = lambda i: (i << w) // m
    label = [color(prefix(u*width), w) for u in chunks]
    order = sorted(chunks, key=lambda u: (label[u], u))
    rank = {u: j for j, u in enumerate(order)}
    stable = 0
    boundaries = 0
    for i in range(m):
        j = 2*(i % (m//2)) + i//(m//2)
        if (prefix(i) != prefix(i//width*width)
                or prefix(j) != prefix(j//width*width)):
            boundaries += 1
            continue
        after = ((i << (w+1)) // m) % (1 << w)
        if prefix(j) != after:
            continue
        if label[i//width] == 0 or label[j//width] == w-max(1, (w-1).bit_length()):
            continue
        assert label[i//width] == label[j//width] + 1
        stable += 1
    assert boundaries <= 2 * width * (1 << w)

    subranges, spans = [], 0
    for u in chunks:
        parts = []
        for z in (0, 1):
            for j in range(u*width, min((u+1)*width, m)):
                if j % 2 != z:
                    continue
                i = j // 2 + z*(m//2)
                v = i // width
                if not parts or parts[-1][0:3] != (u, z, v):
                    parts.append((u, z, v, []))
                parts[-1][-1].append((i, j))
        assert len(parts) <= 4
        for src, _, dst, coords in parts:
            assert all(c == a+1 and d_ == b+2 for (a, b), (c, d_)
                       in zip(coords, coords[1:]))
            spans += (1+abs(rank[src]-rank[dst])) * width * len(coords)
            subranges.append(coords)
    indexed = [t for part in subranges for t in part]
    assert sorted(indexed) == [(i, 2*(i % (m//2)) + i//(m//2)) for i in range(m)]
    return subranges, stable, spans


def main():
    # Check all overlapping window ties. First and last winning positions
    # are the only possible disruptions when the window shifts one bit.
    windows = 0
    for w in range(1, 16):
        counts = Counter()
        for bits in product("01", repeat=w+1):
            a, b = minimizer(bits[:-1]), minimizer(bits[1:])
            counts[a] += 1
            assert a == 0 or b == w-max(1, (w-1).bit_length()) or b+1 == a
            windows += 1
        assert sum(counts.values()) == 1 << (w+1)
    print("sliding windows", windows)
    cases = stable = 0
    for m in range(2, 514, 2):
        for width, w in ((None, None), (4, 6), (8, 7)):
            _, ok, _ = regions(m, width, w)
            stable += ok
            cases += 1
    print("layouts, stable edges", cases, stable)
    data = 0
    for m in (2, 4, 6, 8):
        parts, _, _ = regions(m, 2, 4)
        for word in product((0, 1), repeat=2*m):
            x, y = word[:m], word[m:]
            seen = sum(x[i]*y[j] for part in parts for i, j in part) % 2
            direct = sum(x[i]*y[2*(i % (m//2))+i//(m//2)] for i in range(m)) % 2
            assert seen == direct
            data += 1
    print("second parity data pairs", data)
    for m in (4096, 16386, 65536, 100000):
        _, _, spans = regions(m)
        print("length, total block spans", m, spans)


if __name__ == "__main__":
    main()
