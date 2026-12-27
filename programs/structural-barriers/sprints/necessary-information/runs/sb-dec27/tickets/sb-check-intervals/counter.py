"""A countdown scan, symbolic path audit and a clock-free replay on the diagonal."""
from random import Random


def layout(n):
    # Except for the last group, take ceil(log2(n)) bits.
    r = (n-1).bit_length()
    return [(a, min(n, a+r)) for a in range(0, n, r)]


START = ("read", 0, 0, 0, True)


def gate(n, groups, t, s):
    # Only n, the layout, layer and the one counted label are available.
    if s[0] == "done":
        return "V", t-2*n, s, s
    mode, g, d, j, equal = s
    a, end = groups[g]
    if mode == "wait":
        z = t-2*end
        if j:
            boundary = (z+1) % (1 << (n-end)) == 0
            dest = ("wait", g, 0, j-int(boundary), equal)
            return "V", z, dest, dest
        if end == n:
            return "V", z, ("done", 0), ("done", int(equal))
        # Enter the next group with a real read in this layer.
        g += 1
        mode, a = "read", end
    if mode == "read":
        return ("x", a+d, ("match", g, d, 2*j, equal),
                ("match", g, d, 2*j+1, equal))
    assert mode == "match"
    dest = ("wait", g, 0) if a+d+1 == end else ("read", g, d+1)
    digit = j - (j % 2)
    return ("i", a+d, (*dest, digit, equal and j % 2 == 0),
            (*dest, digit+1, equal and j % 2 == 1))


def symbolic(n):
    # Auxiliary assertions below are in the harness only. Track agreement,
    # an unmatched x bit and the index prefix until the unique selected read.
    groups = layout(n)
    h = 1 << n
    width = 2 + sum(8*(1 << (end-a))-6 for a, end in groups)
    assert n**(len(groups)-1) < h and width <= 16*n*len(groups)
    live = {(START, False): ((0, 0, True, 0, None, None), 0)}
    peak = edges = 0
    for t in range(h+2*n):
        states = {s for s, _ in live}
        peak = max(peak, len(states))
        assert peak <= width
        consumed, nxt = {}, {}
        for (s, last), (prior, runs) in live.items():
            a, z, eq, prefix, unmatched, result = prior
            assert a+z == t and consumed.setdefault(s, (a, z)) == (a, z)
            kind, idx, lo, hi = gate(n, groups, t, s)
            table = kind == "V"
            count = runs+int(table and not last)
            assert count <= len(groups)
            for bit, dest in enumerate((lo, hi)):
                edges += 1
                if table:
                    assert idx == z < h
                    if result is None and dest[0] == "done":
                        assert a == 2*n and z == prefix
                        post = (a, z+1, False, 0, None, int(eq and bit))
                    else:
                        assert lo == hi
                        post = (a, z+1, eq, prefix, unmatched, result)
                else:
                    assert a < 2*n and (kind, idx) == ("xi"[a % 2], a//2)
                    if a % 2:
                        assert unmatched is not None
                        post = (a+1, z, eq and unmatched == bit, 2*prefix+bit, None, None)
                    else:
                        post = (a+1, z, eq, prefix, bit, None)
                key = (dest, table)
                old, worst = nxt.get(key, (post, 0))
                assert old == post
                nxt[key] = post, max(worst, count)
        live = nxt
    for (s, _), (post, _) in live.items():
        assert post[:2] == (2*n, h) and s == ("done", post[-1])
    assert max(runs for _, runs in live.values()) == len(groups)
    return peak, width, edges


def report(n, v):
    # Keep all address branches even for off-diagonal inputs. Compose each
    # pure table stretch into the next active layer by precomposing its row.
    groups = layout(n)
    stretch = {START: START}
    rows = []
    for t in range(2*n+(1 << n)):
        active = False
        row = {}
        for s in set(stretch.values()):
            kind, idx, lo, hi = gate(n, groups, t, s)
            active |= kind != "V"
            if kind == "V":
                lo = hi = (hi if (v >> idx) & 1 else lo)
                idx = 0
            # An x and an i query have the same meaning on a diagonal input.
            row[s] = idx, lo, hi
        if active:
            rows.append({old: row[s] for old, s in stretch.items()})
            stretch = {y: y for _, l, r in row.values() for y in (l, r)}
        else:
            stretch = {old: row[s][1] for old, s in stretch.items()}
    return rows, {old: s[1] for old, s in stretch.items()}


def answer(n, i, code):
    # Neither original times nor a table is needed here.
    rows, final = code
    s = START
    for row in rows:
        idx, lo, hi = row[s]
        s = hi if (i >> (n-1-idx)) & 1 else lo
    return final[s]


def main():
    total = 0
    for n in range(2, 15):
        peak, width, edges = symbolic(n)
        total += edges
        print("n, groups, peak, reserved", n, len(layout(n)), peak, width)
    print("Symbolic reply edges", total)
    rng = Random(17281)
    tables = queries = 0
    for n in range(2, 11):
        h = 1 << n
        examples = range(1 << h) if n <= 3 else (
            0, (1 << h)-1, rng.getrandbits(h), rng.getrandbits(h))
        for v in examples:
            tables += 1
            code = report(n, v)
            for i in range(h):
                assert answer(n, i, code) == (v >> i) & 1
                queries += 1
    print("Clock-free reports and diagonal answers", tables, queries)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
