"""Small exact checks for the finite comparison. Python 3, no external data."""
from collections import Counter
from itertools import combinations, product


def residuals(grid, truth, index):
    parts = {}
    for pt, bit in truth.items():
        parts.setdefault(pt[index], {})[pt[:index]+pt[index+1:]] = bit
    return [parts[v] for v in grid[index]]


def difference_support(grid, truth):
    """The exceptional coordinates from successive nonzero differences."""
    assert any(truth.values())
    if all(truth.values()):
        return set()
    for i in range(len(grid)):
        first, *others = residuals(grid, truth, i)
        for other in others:
            if first != other:
                diff = {pt: bit ^ other[pt] for pt, bit in first.items()}
                inside = difference_support(grid[:i]+grid[i+1:], diff)
                return {i} | {k+(k >= i) for k in inside}
    raise AssertionError("a nonconstant function with no differing edge")


def check_width():
    # Independent calculation of degree in the basis of indicators at
    # nonzero coordinate values. Invert the subset sums in characteristic two.
    grid = ((0, 1), (0, 1, 2), (0, 1))
    pts = list(product(*grid))
    sizes = Counter()
    for mask in range(1, 1 << len(pts)):
        f = {pt: mask >> j & 1 for j, pt in enumerate(pts)}
        coeff = f.copy()
        for i in range(len(grid)):
            for pt in pts:
                if pt[i]:
                    coeff[pt] ^= coeff[pt[:i]+(0,)+pt[i+1:]]
        degree = max(sum(x != 0 for x in pt) for pt in pts if coeff[pt])
        keep = difference_support(grid, f)
        assert len(keep) <= degree
        projection = {tuple(x for i, x in enumerate(pt) if i not in keep)
                      for pt in pts if f[pt]}
        assert len(projection) == len(list(product(
            *(g for i, g in enumerate(grid) if i not in keep))))
        sizes[degree] += 1
    return dict(sorted(sizes.items()))


def subsets(n):
    return [frozenset(i for i in range(n) if m >> i & 1)
            for m in range(1 << n)]


def check_replay():
    sets = subsets(5)
    counts = Counter()
    for old, new, seen in product(sets, repeat=3):
        if (old ^ new) & seen or len(old & new) < min(4, len(old)):
            continue
        for prop in seen:
            for before in (old if len(old) == 3 else [None]):
                if len(new) == 3:
                    afters = [before] if old == new else new - seen
                    assert afters
                else:
                    afters = [None]
                options = [0, 1] if len(old) >= 4 and prop in old else [int(prop == before)]
                for after, bit in product(afters, options):
                    assert not bit or prop in new
                    if len(new) <= 3:
                        assert bit == int(prop == after)
                    counts[min(len(new), 4)] += 1
    return dict(sorted(counts.items()))


# One width of eight names. In the smaller world all active names are in
# the first four. That gives just four relevant triple coordinates.
NAMES = tuple(range(8))
BASE = NAMES[:4]
TRIPLES = tuple(combinations(BASE, 3))
CODES = ("row", "copy", "dense", "switch", "branch", "constant", "empty")
HEIGHT = 6


def verify(j, code, w, read):
    if code == "row":
        return read((0, "raw", w))
    if code == "copy":
        return read((0, "raw", w)) if j == 1 else verify(j, "row", w, read)
    if code == "dense":
        return w in BASE or read((0, "raw", w))
    if w not in BASE or code == "empty":
        return False
    if code == "constant":
        return w != 3
    if j == 1:
        return w != (2 if code == "switch" else 1)
    if code == "switch":
        return w == 0 or read((j-1, "branch", (w+1) % 4)) or w == 3
    if read((j-1, "dense", w)):
        return read((j-1, "switch", w)) or w == 1
    return not read((j-1, "constant", w))


def world(row, win, archive=None):
    bits = {(0, "raw", w): int(w in row) for w in NAMES}
    active = {}
    for j in range(1, HEIGHT+1):
        for code in CODES:
            words = tuple(w for w in NAMES if verify(j, code, w, bits.__getitem__))
            active[j, code] = words
            winners = Counter(win[t] for t in combinations(words, 3))
            for w in NAMES:
                key = j, code, w
                if archive is None:
                    bit = winners[w] % 2
                else:
                    bit = int(len(words) == 3 and win[words] == w)
                    if key in archive:
                        if len(words) <= 3:
                            assert archive[key] == bit
                        bit = archive[key]
                assert not bit or w in words
                assert len(words) != 3 or bit == int(win[words] == w)
                bits[key] = bit
    return bits, active


def observer(old, bits):
    visits = {}
    def ask(q):
        visits[q] = bits[q]
        return visits[q]
    for w in old:
        flag = ask((HEIGHT, "dense", w))
        ask((HEIGHT, "branch" if flag else "switch", w))
        ask((HEIGHT, "empty", w))
        ask((HEIGHT, "constant", w))
        ask((HEIGHT, "row", w))
        ask((HEIGHT-1, "copy", w))
        ask((1, "row", w))
        ask((0, "raw", w))
    return visits


def check_nesting():
    counts = Counter()
    for size in (1, 2):
        old = tuple(range(size))
        provisional = {pt: world(old, dict(zip(TRIPLES, pt)))
                       for pt in product(*TRIPLES)}
        for start, (bits, _) in provisional.items():
            initial = observer(old, bits)
            pending, archive = initial.copy(), {}
            names, lists, fixed = set(old), [], {}
            grid = TRIPLES
            point = start
            for j in range(HEIGHT, 0, -1):
                valid = {pt: int(all(provisional[pt][0][q] == b
                                     for q, b in pending.items()))
                         for pt in product(*grid)}
                assert valid[point]
                free = difference_support(grid, valid)
                counts["adjustable"] += len(free)
                for i in free:
                    names.update(TRIPLES[i])
                here = {q: b for q, b in pending.items() if q[0] == j}
                names.update(q[2] for q in here)
                seen = frozenset(names)
                lists.append(seen)
                grid = tuple(tuple(a for a in g if a not in seen) or g for g in grid)
                target = tuple(g[-1] for g in grid)
                point = next(pt for pt in product(*grid) if valid[pt] and
                             all(pt[i] == target[i] for i in range(4) if i not in free))
                data, accepted = provisional[point]
                archive.update(here)
                for q in here:
                    del pending[q]

                def record(q):
                    assert q[0] < j
                    assert pending.setdefault(q, data[q]) == data[q]
                    return data[q]

                for code in sorted({q[1] for q in here}):
                    words = accepted[j, code]
                    for w in seen.union(words[:4]):
                        assert bool(verify(j, code, w, record)) == (w in words)
                    if len(words) == 3:
                        i = TRIPLES.index(words)
                        fixed[words] = point[i]
                        names.update(words)
                        grid = grid[:i]+((point[i],),)+grid[i+1:]
                counts["audits"] += 1
            assert all(q[0] == 0 for q in pending)
            avoid = names | {q[2] for q in pending}
            marked = old + tuple(w for w in NAMES if w not in avoid)[:3-size]
            assert len(marked) == 3
            win = {}
            for t in combinations(NAMES, 3):
                possible = set(t)
                for seen in lists:
                    # A previously bound triple can cross earlier sets,
                    # but it is internal from the following audit onwards.
                    possible = possible - seen or possible
                if t in fixed:
                    assert fixed[t] in possible
                win[t] = fixed.get(t, min(possible))
            assert win[marked] not in old
            for row in (old, marked):
                done, active = world(row, win, archive)
                assert observer(old, done) == initial
                assert all(done[q] == b for q, b in archive.items())
                parity, _ = world(row, win)
                if any(parity[q] != done[q] for q in archive):
                    counts["parity_discarded"] += 1
                for j in range(1, HEIGHT+1):
                    assert active[j, "row"] == active[j, "copy"] == row
            counts[f"size_{size}"] += 1
    assert counts["parity_discarded"] and counts["adjustable"]
    return dict(sorted(counts.items()))


def check_pairs():
    # Block numbers 0..511: a root and all canonical or padded nonroot
    # indices. A left label has a two-bit address and six padding bits.
    def endpoints(active):
        def succ(v):
            return v | 1 if v // 2 in active else v ^ 1

        def pred(v):
            return v & ~1 if v // 2 in active else v ^ 1

        assert pred(0) == 0 and succ(0) and pred(succ(0)) == 0
        return {v: 1 if v & 1 else -1 for v in range(1, 1024)
                if (succ(pred(v)) == v) != (pred(succ(v)) == v)}

    counts = Counter()
    for marks, bit, port in product(subsets(4), (0, 1), (0, 1)):
        left = endpoints({0} | {256 + 64*z for z in marks})
        right = endpoints({0} | {256 + 64*a + 16*b + 4*c + d
                                for a, b, c, d in combinations(sorted(marks), 4)})
        pairs = {}
        for a, b in product(left, right):
            la = bit if a != 1 and a % 2 == port else 1-bit
            lb = bit if b == 1 else 1-bit
            if la == lb:
                pairs[a, b] = la, left[a]*right[b]
        genuine = {w: sign for w, (label, sign) in pairs.items() if label == bit}
        assert genuine == {(512+128*z+port, 1): 2*port-1 for z in marks}
        assert len(pairs)-len(genuine) == (10 if len(marks) == 4 else 0)
        counts[len(marks)] += 1
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    print("Degree", check_width())
    print("Replay by final size (four includes larger)", check_replay())
    print("Six levels", check_nesting())
    print("Common pairs by row size", check_pairs())
