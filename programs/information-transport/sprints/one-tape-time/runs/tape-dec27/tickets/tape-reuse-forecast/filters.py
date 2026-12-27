"""Finite tests for signed cancellation, offset choice and filters."""
from itertools import product


def choose(a, b):
    # Compare means by cross multiplication. Keep both children's
    # subtotals from each side, never an individual donor's total.
    lo, hi = 0, len(a)
    left, right = [sum(a)], [sum(b)]
    while hi - lo > 1:
        m = (lo + hi) // 2
        for v, record in ((a, left), (b, right)):
            record.extend((sum(v[lo:m]), sum(v[m:hi])))
        if (left[-2]+right[-2])*(hi-m) <= (left[-1]+right[-1])*(m-lo):
            hi = m
        else:
            lo = m
    return lo, tuple(left), tuple(right)


def filters():
    # With two offset totals (x, y), selecting offset zero requires
    # x <= y. The selection event is not itself a rectangle.
    assert sum(choose((x, 0), (0, y))[0] == 0
               for x, y in product(range(2), repeat=2)) == 3
    assert sum(x+y <= 1 for x, y in product(range(2), repeat=2)) == 3
    tests = kept = classes = 0
    for w in range(1, 6):
        counts = list(product(range(3), repeat=w))
        groups = {}
        for a, b in product(counts, repeat=2):
            key = choose(a, b)
            i = key[0]
            tests += 1
            assert w*(a[i]+b[i]) <= sum(a)+sum(b)
            if sum(a)+sum(b) <= 2*w:
                groups.setdefault(key, set()).add((a, b))
                kept += 1
        classes += len(groups)
        for pairs in groups.values():
            xs, ys = map(set, zip(*pairs))
            assert len(pairs) == len(xs) * len(ys)
    return tests, kept, classes


def stars():
    # Two targets, three selected source bits per target. For each
    # coloring splitting both stars, free one crossing pair per star.
    tests = 0
    for side in product((0, 1), repeat=8):
        pairs = []
        for y in (0, 4):
            j = next((z for z in range(y+1, y+4) if side[z] != side[y]), None)
            if j is None:
                break
            pairs.append((y, j) if side[y] == 0 else (j, y))
        if len(pairs) < 2:
            continue
        free = {i for pair in pairs for i in pair}
        other = sorted(set(range(8))-free)
        for fixed in product((0, 1), repeat=4):
            bits = [0]*8
            for i, v in zip(other, fixed):
                bits[i] = v
            H = []
            for x in range(4):
                row = []
                for y in range(4):
                    for i, (l, r) in enumerate(pairs):
                        bits[l] = (x >> i) & 1
                        bits[r] = (y >> i) & 1
                    q = sum(bits[t]*sum(bits[t+1:t+4]) for t in (0, 4))
                    row.append((-1)**q)
                H.append(row)
            for i, j in product(range(4), repeat=2):
                assert sum(row[i]*row[j] for row in H) == 4*(i == j)
            # For a given row subset the best column subset takes
            # the positive entries, or all negative ones.
            for mask in range(16):
                sums = [sum(row[j] for i, row in enumerate(H) if mask >> i & 1)
                        for j in range(4)]
                assert sum(max(x, 0) for x in sums) <= 8
                assert sum(min(x, 0) for x in sums) >= -8
                tests += 1
    return tests


def distances():
    # Small scale ratios and negative work positions, including ties.
    tests = 0
    for w in range(1, 5):
        for j in (2, 3, 5):
            cw = j*w
            for y, a, b, c in product(range(-4, 5), repeat=4):
                def split(width, offset):
                    return any((x-offset)//width != (y-offset)//width
                               for x in (a, b, c))
                long = max(abs(x-y) for x in (a, b, c)) >= w
                if long:
                    assert all(split(w, o) for o in range(w))
                else:
                    assert sum(split(cw, o) for o in range(cw)) <= 3*w
                tests += 1
            for x, o in product(range(-cw, cw), range(w)):
                assert len({(z-o)//w for z in range(x, x+cw)}) <= j+1
    return tests


if __name__ == "__main__":
    print("descent cases, kept, rectangles", filters())
    print("star slices with row masks", stars())
    print("distance tuples", distances())
