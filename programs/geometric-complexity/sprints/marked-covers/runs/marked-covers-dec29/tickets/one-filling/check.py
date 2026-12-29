"""Read the literal JSON back. No geometry or peripheral theorems are assumed."""

from io import StringIO
from itertools import groupby, product
import json

from filling import emit


def printed(source, period):
    stream = StringIO()
    emit(source, period, stream)
    return stream.getvalue()


def connected(n, letters):
    """Contract braid arcs and join both cap matchings on the top vertices."""
    origin = list(range(n))
    for letter in letters:
        i = abs(letter)
        origin[i - 1], origin[i] = origin[i], origin[i - 1]
    graph = [{j ^ 1} for j in range(n)]
    for a, b in zip(origin[::2], origin[1::2]):
        graph[a].add(b)
        graph[b].add(a)
    seen, todo = set(), [0]
    while todo:
        j = todo.pop()
        if j not in seen:
            seen.add(j)
            todo.extend(graph[j] - seen)
    return len(seen) == n


def fox(colors, letters, q):
    """One crossing at a time, on the actual output."""
    x = list(colors)
    for c in letters:
        i = abs(c) - 1
        a, b = x[i], x[i + 1]
        if c > 0:
            x[i], x[i + 1] = b, (2 * b - a) % q
        else:
            x[i], x[i + 1] = (2 * a - b) % q, a
    return x


def audit(source, period, *, test_center=False):
    raw = printed(source, period)
    data = json.loads(raw)
    m = source["strands"] // 2
    b = max(4, m)
    braid = source["crossings"] + list(range(2 * m, 2 * b, 2))
    length = len(braid)
    word = data["crossings"]
    assert data["strands"] == 2 * b and data["right_over_positive"]
    assert data["start_down"] == source.get("start_down", 1)
    assert data["slope"] == [1, 15]
    p, s = data["slope"]
    assert abs(p) == 1 and abs(1 * s - 0 * p) > 8
    assert connected(2 * b, word)
    assert data["top_directions"][data["start_down"] - 1] == 1
    for side in ("top", "bottom"):
        assert data[side + "_caps"] == [[i, i + 1] for i in range(1, 2 * b, 2)]
        signs = data[side + "_directions"]
        assert len(signs) == 2 * b and set(signs) == {-1, 1}
        assert all(signs[j] + signs[j ^ 1] == 0 for j in range(2 * b))
    positions = list(data["top_directions"])
    for c in word:
        i = abs(c)
        positions[i - 1], positions[i] = positions[i], positions[i - 1]
    assert positions == data["bottom_directions"]

    # Parse maximal constant-index runs. Adjacent slots have distinct indices.
    runs = iter(groupby(word, key=abs))
    height = 4 * (length + b) - 1
    width = 2 * (b - 2)
    distance = (height + 1 + width - 1) // width
    assert height % 2 == 1 and b >= 4 and distance > 2
    center = []
    for r in range(height):
        for j in range(2 - r % 2, 2 * b, 2):
            idx, slot = next(runs)
            letters = list(slot)
            assert idx == j and len(set(letters)) == 1
            count = len(letters)
            a = count if letters[0] > 0 else -count
            e = 0
            if r < 2 * length and abs(braid[r // 2]) == j:
                e = 1 if braid[r // 2] > 0 else -1
            assert (a - e) % period == 0 and (a - e) % 2 == 0
            assert 4 <= abs(a) <= 6 * period
            if 2 * length <= r < height - 2 * length:
                assert a == (-4 if r == height // 2 else -2) * period
                center.extend(letters)
    assert next(runs, None) is None
    w = sum(1 if c > 0 else -1 for c in braid)
    expected = 4 * period * (2 * b - 1) * (2 * length + b) + (1 - 2 * period) * w
    assert len(word) == expected <= 6 * period * b * height

    # Adjacent equal pairs span the kernel of the alternating sum, even over
    # a composite modulus. Include odd starts as well as top-cap generators.
    q = 2 * period + 1
    for j in range(2 * b - 1):
        x = [int(i in (j, j + 1)) for i in range(2 * b)]
        assert fox(x, word, q) == x
    if test_center:
        for j in range(2 * b):
            x = [int(i == j) for i in range(2 * b)]
            y = fox(x, center, q)
            assert y == [(z - 2 * (-1) ** j) % q for z in x] and y != x
    return b, height, distance, len(word)


def reject(source, period):
    try:
        printed(source, period)
    except ValueError:
        return
    raise AssertionError((source, period))


def composite(k):
    # Topology-only input from based-plat/source.md, equation (1).
    word = []
    for i in range(1, k + 1):
        for j in [2 * i - 1, 2 * i] * 5:
            word.extend([1 - 2 * j, 2 * j, 2 * j - 1])
    return {"strands": 4 * k + 2, "crossings": word, "start_down": 1}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    empty = {"strands": 2, "crossings": []}
    print("empty", audit(empty, 2, test_center=True))
    for p in (0, -2, 1, 3):
        reject(empty, p)
    for bad in ({"strands": 4}, {"strands": 3}, {"crossings": [0]},
                {"crossings": [-2]}, {"top_caps": [[2, 1]]}, {"start_down": 3},
                {"right_over_positive": False}, {"bottom_directions": [-1, 1]}):
        reject(empty | bad, 2)
    counts = [0, 0]
    for m in range(1, 5):
        alphabet = [s * i for i in range(1, 2 * m) for s in (-1, 1)]
        for t in range(4):
            for word in product(alphabet, repeat=t):
                source = {"strands": 2 * m, "crossings": list(word), "start_down": 2 * m}
                knot = connected(2 * m, word)
                counts[knot] += 1
                if knot:
                    for p in (2, 4):
                        audit(source, p)
                else:
                    reject(source, 2)
    print("short words (links rejected, knots tested twice)", counts)
    for k, p in ((1, 6), (2, 60), (3, 120)):
        source = composite(k)
        assert printed(source, p) == printed(source | {"probes": [[1, -3]]}, p)
        print("summands", k, "period", p, audit(source, p, test_center=True))
    print("long slots", audit(empty, 1024, test_center=True))
