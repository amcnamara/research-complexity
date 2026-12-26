"""Tables of score restrictions and two placements on a four-track chain."""
from itertools import combinations_with_replacement, product


def columns(keys):
    out = set()
    even, odd = [], []
    prev = None
    for r, f in sorted(set(keys)):
        if f == 0 and prev == 1:
            even.append(r)
        if f == 1 and prev != 1:
            odd.append(r)
        out.add((r, f, len(even)))
        prev = f
    return tuple(even), tuple(odd), out


def E(col, r):
    return sum(t <= r for t in col[0])


def O(col, r, f):
    return sum(2*t+1 <= 2*r+f for t in col[1])


def local():
    cases = 0
    for select in range(1, 1 << 12):
        keys = [divmod(i, 2) for i in range(12) if select >> i & 1]
        col = columns(keys)
        for r, f, rank in col[2]:
            assert (E(col, r), O(col, r, f)) == (rank, rank+f)
        for r in range(6):
            for f in (0, 1):
                assert 0 <= O(col, r, f)-E(col, r) <= 1
                assert O(col, r+1, f)-O(col, r, f) in (0, 1)
                assert E(col, r+1)-E(col, r) in (0, 1)
                cases += 1
    return cases


def crossing():
    cases = signed = one_sided = 0
    tracks = list(combinations_with_replacement(range(3), 5))
    labels = (0, 0, 1, 1)
    layers = (1, 2, 3)
    h = len(layers)
    for paths in product(tracks, repeat=4):
        cols = [columns([(p[i], y) for p, y in zip(paths, labels)]) for i in layers]
        R = sum(len(c[0]) for c in cols)
        d = [max(p[-1]-p[0] for p, f in zip(paths, labels) if f == y)
             for y in (0, 1)]
        direction = int(d[0] > d[1])
        delta = min(d)
        if delta < max(d):
            one_sided += 1
        B, A = h-delta, 0 if direction else delta
        for f, p in zip(labels, paths):
            for offset in (0, 1):
                low, high = offset-1, offset
                oe, ee = (low, high) if direction else (high, low)
                o = sum(O(c, p[i+oe], f) for i, c in zip(layers, cols))
                e = sum(E(c, p[i+ee]) for i, c in zip(layers, cols))
                assert e <= R
                assert o >= e+A+B if f else o <= e+A
                address = e//B
                assert address <= R//B
                for j in range(R//B+1):
                    odd = e >= (j+1)*B or (e >= j*B and o >= (j+1)*B+A)
                    assert odd == (2*address+f >= 2*j+1)
                signed += address != 0
                cases += 1
    return cases, signed, one_sided


if __name__ == "__main__":
    print("local", local())
    print("shifts, nonzero addresses, asymmetric rows", crossing())
