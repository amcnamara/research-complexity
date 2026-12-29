"""Decode edge paths directly from the serialized output of mesh.py."""

from bisect import bisect_right


def cut_port(data, cut, position, *, incoming=False):
    """Crossing count above a cut, one-based position. Prefer an active end."""
    if not 1 <= position <= len(data["lanes"]):
        raise ValueError("invalid position")
    lane = data["lanes"][position-1]
    i = bisect_right(lane, cut, key=lambda span: span[0]) - 1
    if i < 0 or cut > lane[i][1]:
        raise ValueError("cut outside plat")
    _, last, upper, lower = lane[i]
    return lower if incoming and cut == last else upper


def original_port(data, letter, position, *, after=False):
    """Read a zero-based source letter at entry or exit on any strand."""
    if data["source_count"] is None or not 0 <= letter < data["source_count"]:
        raise ValueError("missing or invalid original letter")
    slot = data["source_start"] + letter
    cut = data["slot_cuts"][slot + int(after)]
    return cut_port(data, cut, position, incoming=not after)


def geometric(data, tag):
    """Vertex path of a geometric meridian, with the common base at both ends."""
    ring = data["rims"][data["ports"][tag]]
    v, z = divmod(ring[0], 6)
    stem = [6*v+h for h in range(z, 5)]
    while v is not None:
        stem.append(6*v+5)
        v = data["front_parent"][v]
    if stem[-1] != data["base"]:
        raise ValueError("wrong root")
    return stem[::-1] + list(ring[1:][::data["directions"][tag]]) + stem


def edge_walk(data, word):
    """Expand signed geometric letters numbered from one in sorted port order."""
    names = sorted(data["ports"])
    result = [data["base"]]
    for a in word:
        if not 1 <= abs(a) <= len(names):
            raise ValueError("bad letter")
        segment = geometric(data, names[abs(a)-1])
        if a < 0:
            segment.reverse()
        result.extend(segment[1:])
    return result


def checks():
    from io import StringIO
    import json
    from actions import linear, propagate, r
    from mesh import Page, emit, metadata

    small = linear.replace(dict(strands=2, crossings=[1, -1], start_down=2), 2)
    buf = StringIO()
    emit(small, buf)
    serial = json.loads(buf.getvalue())
    page = Page(small)
    expected = json.loads(json.dumps(metadata(page)))
    assert {k: v for k, v in serial.items() if k != "tetrahedra"} == expected
    for tag in page.ports:
        w = page.based(tag)
        assert w == geometric(serial, tag)
        i = page.numbers[tag]
        assert edge_walk(serial, [i, -i]) == w + w[-2::-1]
    print("serialized ports and inverse paths", len(page.ports))

    original = dict(strands=6, crossings=r.expand(r.six(30, 3, 5)))
    top = r.pairs(r.A, r.M, r.B)
    new = linear.replace(original, 60)
    p = Page(new)
    out = json.loads(json.dumps(metadata(p)))
    values = propagate(new, top)
    state = list(top)
    checks, seen = 0, set()
    for j, a in enumerate(original["crossings"]):
        i = abs(a)-1
        for after in (False, True):
            if after:
                x, y = state[i:i+2]
                state[i:i+2] = (y, r.frame(x, y)) if a > 0 else (r.frame(y, r.inv(x)), x)
            for k, color in enumerate(state):
                tag = original_port(out, j, k+1, after=after)
                if k in (i, i+1):
                    assert tag not in seen
                    seen.add(tag)
                assert geometric(out, tag) == p.based(tag)
                assert values[tag] == color
                checks += 1
    for k in range(6):
        assert values[f"t{k+1}"] == top[k] and values[f"b{k+1}"] == state[k]
    print("original cut readings, distinct active end rims, cap ends", checks, len(seen), 12)
    # One completely empty lane spans the whole braid, including a long run.
    p = Page(linear.replace(dict(strands=4, crossings=[2]*10001), 2))
    data = metadata(p)
    n = len(p.data["crossings"])
    assert data["lanes"][3] == [(0, n, "t4", "b4")]
    assert {cut_port(data, j, 4) for j in range(n+1)} == {"t4"}
    print("idle cuts represented by one interval", n+1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    checks()
