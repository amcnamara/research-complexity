"""Trace literal signed diagrams with one path product per physical strand."""
from shared import braid, cases, labels, layout
from blocks import conjugator, data, frame, inv, mul, pairs, perm, power, propagate
from orders import select
from witness import cap, fold, joined, old_cap, trace, transitive


def walk(top, letters, audit=None):
    # Joins change the directions on some upper pairs. Read them from wiring.
    n = len(top)
    assert all(top[i] == inv(top[i ^ 1]) for i in range(n))
    ends = list(range(n))
    for s in letters:
        i = abs(s)-1
        ends[i], ends[i+1] = ends[i+1], ends[i]
    bottom = [0]*n
    for i, p in enumerate(ends):
        bottom[p] = i
    tour = {}
    p, direction = 0, 1
    while p not in tour:
        tour[p] = direction
        p = ends[bottom[p] ^ 1] if direction == 1 else p ^ 1
        direction = -direction
    assert (p, direction, len(tour)) == (0, 1, n)
    at = list(range(n))
    colors = list(top)
    one = perm(len(top[0]))
    path = [one]*n
    w = 0
    for step, s in enumerate(letters, 1):
        i = abs(s)-1
        u, o = (i, i+1) if s > 0 else (i+1, i)
        p, q = at[u], at[o]
        g = colors[o] if s > 0 else inv(colors[o])
        path[p] = mul(path[p], g)
        colors[u] = frame(colors[u], g)
        w += (1 if s > 0 else -1) * tour[p] * tour[q]
        at[u], at[o] = q, p
        colors[u], colors[o] = colors[o], colors[u]
        if audit and step == len(letters)-(n-1):
            # Pure part, after suffix rotation and immediately before beta.
            seam, count = audit
            assert at == list(range(n))
            norm = path.copy()
            for index in (1, 2):
                norm[index] = mul(power(top[index], count), norm[index])
            assert all(norm[j] == norm[j+1] for j in range(0, seam-1, 2))
            assert all(norm[j] == norm[j+1] for j in range(seam, n-1, 2))
            assert norm[-1] == norm[seam-1] == one
    if any(colors[i] != inv(colors[i ^ 1]) for i in range(n)):
        return None
    assert at == ends
    for i, p in enumerate(at):
        assert frame(top[p], path[p]) == colors[i]
    m = top[0]
    raw = one
    for p, direction in tour.items():
        raw = mul(raw, path[p] if direction == 1 else inv(path[p]))
    assert frame(m, raw) == m
    return mul(power(m, -w), raw), raw, w


def compare(k, rows):
    w, _ = braid(k, rows)
    seam, n = layout(k, len(rows))
    for i, (r, j) in enumerate(rows):
        u = propagate(labels(k, rows, i), w)
        for count in (j, j+r):
            t = walk(u, fold(n, w, 2*count), (seam, count))
            assert t and t[0] == perm(k) and t[2] == -1-2*count
        print("trivial preferred longitude and paired corrected paths:", k, r, j, flush=True)
    return w


def full(k, w, periods):
    rows = cases(k)
    n = layout(k, len(rows))[1]
    old, prefix = old_cap(k)
    cyclic = pairs(*([old[-2]]*(n//2)))
    old, source = joined([(old, prefix), (cyclic, fold(n, w, 0))])
    pos = len(source) - (len(w) + n + 1)
    assert source[pos-1:pos+2] == [6*k+4, 6*k+2, -6*k-4]
    assert transitive(old)

    def fills(top, letters):
        t = walk(top, letters)
        return t and mul(top[0], power(t[0], 15)) == perm(k)

    assert fills(old, source)
    print("degree, strands, initial crossings, slot:", k, len(old), len(source), pos+1,
          flush=True)
    for p in periods:
        r = select(k, p)
        j = (p//2) % r
        u = propagate(labels(k, rows, rows.index((r, j))), w)
        a = u[0]
        left, word = cap(a, [b for _, b in data["factors"](a)])
        g = conjugator(left[-2], a)
        left = [frame(b, g) for b in left]
        top, after = joined([(left, word), (u, fold(n, w, p))])
        assert after == source[:pos] + [source[pos]]*p + source[pos:]
        assert transitive(top) and transitive(u)
        assert fills(old, after) and fills(top, after)
        assert walk(top, source) is None
        if p == periods[0]:
            # Check the streaming calculation against the independent tour
            # reconstruction and local meridian corrections of the parent.
            t = trace(top, after)
            assert (t[3], t[2], t[4]) == walk(top, after)
        print("increment, order, residue, edited length:", p, r, j, len(after), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    full(6, compare(6, cases(6)), (60, 40, 24, 2))
    compare(7, [(7, 2), (7, 4), (4, 3)])
