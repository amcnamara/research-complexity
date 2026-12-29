"""Exact finite diagnostics for linear.py. Run without -O."""

from itertools import pairwise, product
from linear import replace


def cut_space(b, word):
    """Independent test for any connected shadow, including multi-component plats."""
    columns = [[] for _ in range(2 * b)]
    for v, a in enumerate(word):
        i = abs(a)
        columns[i - 1].append(v)
        columns[i].append(v)
    edges = []
    for j in range(b):
        walk = columns[2 * j] + columns[2 * j + 1][::-1]
        edges.extend(zip(walk, walk[1:] + walk[:1]))
    assert len(edges) == 2 * len(word)
    incidence = [0] * len(word)
    for k, (u, v) in enumerate(edges):
        incidence[u] ^= 1 << k
        incidence[v] ^= 1 << k
    pivots = {}
    for row in incidence:
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    assert len(pivots) == len(word) - 1

    def remainder(row):
        for i in sorted(pivots, reverse=True):
            if (row >> (i - 1)) & 1:
                row ^= pivots[i]
        return row

    # Two distinct unit vectors coincide modulo the cut space iff their sum is a cut.
    return len({remainder(1 << k) for k in range(len(edges))}) < len(edges)


def knot_tour(n, word, down):
    """Physically traverse both over- and underpasses, starting at down."""
    paths = [[] for _ in range(n)]
    strand = list(range(n))
    for v, a in enumerate(word):
        i = abs(a) - 1
        assert 0 <= i < n - 1
        left, right = strand[i:i + 2]
        paths[left].append((v, a < 0))
        paths[right].append((v, a > 0))
        strand[i:i + 2] = right, left
    bottom_port = [0] * n
    for i, s in enumerate(strand):
        bottom_port[s] = i
    travel, top = [], [0] * n
    s, direction = down - 1, 1
    while not top[s]:
        top[s] = direction
        travel.extend(paths[s][::direction])
        s = strand[bottom_port[s] ^ 1] if direction == 1 else s ^ 1
        direction *= -1
    assert (s, direction) == (down - 1, 1)
    if 0 in top:
        return None
    return travel, top, [top[s] for s in strand]


def tour_cut(travel):
    """Find a proper nonempty interval closed under pairing the two visits."""
    opened, starts = {}, []
    for end, (v, _) in enumerate(travel):
        if v not in opened:
            starts.append((end, len(opened)))
            opened[v] = end
        else:
            first = opened.pop(v)
            while starts and starts[-1][0] > first:
                starts.pop()  # This second visit would lack its first visit.
            if starts and starts[-1][1] == len(opened):
                if starts[-1][0] > 0 or end + 1 < len(travel):
                    return True
    assert not opened
    return False


def check(n, word, period, down=1):
    source = {"strands": n, "crossings": word, "start_down": down}
    data = replace(source, period)
    assert data == replace(dict(source, marks=[[1, -1]], scores=[12]), period)
    b = max(2, n // 2)
    assert data["strands"] == 2 * b and data["start_down"] == down
    assert data["top_caps"] == data["bottom_caps"] == [[2*j+1, 2*j+2] for j in range(b)]
    assert data["slope"] == [1, 15] and data["right_over_positive"] is True

    x = list(range(2, 2 * b, 2))
    y = [i - 1 for i in x]
    w = word + ([2] if n == 2 else [])
    indices = x + y + list(map(abs, w)) + x
    old = [0] * len(x + y) + [(a > 0) - (a < 0) for a in w] + [0] * len(x)
    assert data["source_start"] == len(x + y) and data["source_count"] == len(word)
    out, cuts = data["crossings"], data["slot_cuts"]
    assert cuts[0] == 0 and cuts[-1] == len(out)
    d = sum((1 if a > 0 else -1) * (-1)**abs(a) for a in w)
    r = (len(w) - abs(d)) // 2
    assert len(out) == 3 * period * (b-1) + len(w) + (period - 2) * r
    for (lo, hi), i, e in zip(pairwise(cuts), indices, old, strict=True):
        sign = (-1 if d < 0 else 1) * (-1)**i
        assert lo < hi <= lo + period
        assert out[lo:hi] == [sign * i] * (hi-lo)
        assert (sign * (hi-lo) - e) % period == 0

    trip, top, bottom = knot_tour(2 * b, out, down)
    assert (top, bottom) == (data["top_directions"], data["bottom_directions"])
    assert (top, bottom) == knot_tour(2 * b, w, down)[1:]
    assert top[:n] == knot_tour(n, word, down)[1]
    assert len(trip) == 2 * len(out)
    corner = cuts[len(x)]
    neighbors = set()
    for (u, over), (v, next_over) in zip(trip, trip[1:] + trip[:1]):
        assert u != v and over != next_over
        if u == corner:
            neighbors.add(v)
        if v == corner:
            neighbors.add(u)
    assert neighbors == {0, period - 1, corner + 1}
    assert not tour_cut(trip)
    if len(out) <= 60:
        assert not cut_space(b, out)
    return len(out)


def reject(source, period):
    try:
        replace(source, period)
    except ValueError:
        return
    raise AssertionError((source, period))


def census():
    for b in range(2, 7):
        x = tuple(range(2, 2 * b, 2))
        count = bad = 0
        for length in range(5):
            for middle in product(range(1, 2*b), repeat=length):
                word = x + middle + x
                found = cut_space(b, word)
                assert found == any(i not in middle for i in range(3, 2*b-1, 2))
                t = knot_tour(2*b, word, 1)
                if t is not None:
                    assert tour_cut(t[0]) == found
                count += 1
                bad += found
        print("pairs, shadows, cut", b, count, bad)

    knots = others = 0
    for n in (2, 4, 6, 8):
        letters = [s*i for s in (1, -1) for i in range(1, n)]
        for length in range(4):
            for word in product(letters, repeat=length):
                if knot_tour(n, word, n) is None:
                    reject({"strands": n, "crossings": list(word), "start_down": n}, 2)
                    others += 1
                else:
                    for p in (2, 4):
                        check(n, list(word), p, n)
                    knots += 1
    print("short knots, other links", knots, others)
    assert (knots, others) == (353, 3987)


def sign_variants():
    def alternating(tour):
        return all(a != b for (_, a), (_, b) in zip(tour, tour[1:] + tour[:1]))

    count = 0
    for n in (4, 6, 8):
        for length in range(1, 6):
            for word in product(range(1, n), repeat=length):
                if knot_tour(n, word, 1) is None:
                    continue
                variants = product(*[(i, -i) for i in word])
                actual = {w for w in variants if alternating(knot_tour(n, w, 1)[0])}
                expected = {tuple(d * i * (-1)**i for i in word) for d in (1, -1)}
                assert actual == expected
                count += 1
    print("knot shadows with exactly two alternating signings", count)
    assert count == 2435


def stress():
    bare = {"strands": 2, "crossings": []}
    for p in (0, -2, 1, 3, 2.0):
        reject(bare, p)
    for update in (dict(strands=3), dict(start_down=0), dict(crossings=[0]),
                   dict(right_over_positive=False), dict(crossings=[-2]),
                   dict(top_caps=[]), dict(bottom_directions=[1, 1])):
        reject(bare | update, 2)
    smallest = replace(bare, 2)
    assert smallest["crossings"] == [2, 2, -1, -1, 2, 2, 2]
    assert smallest["slot_cuts"] == [0, 2, 4, 5, 7]
    for n, word, p in [(2, [1]*1000, 60), (4, [2]*10001, 60),
                       (4, [2, -2]*500 + [2], 60), (6, [2, 4] + [-5]*500, 60)]:
        print("run strands, letters, period, crossings", n, len(word), p, check(n, word, p))
    for k in (2, 19, 250):
        n = 2 * (k + 1)
        word = [i for i in range(2, n, 2) for _ in range(3)]
        assert tour_cut(knot_tour(n, word, 1)[0])
        for p in (2, 60):
            x = [i for i in range(2, n, 2) for _ in range(p)]
            assert tour_cut(knot_tour(n, x + word + x, 1)[0])
            total = check(n, word, p)
            assert total == (3*p + 3) * k
            print("summands, period, crossings", k, p, total)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    stress()
    census()
    sign_variants()
