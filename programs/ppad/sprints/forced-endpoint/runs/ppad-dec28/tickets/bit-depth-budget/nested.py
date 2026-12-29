"""Finite incidence census for the three small towers in composition.md.

The sole inputs to this test are the built-in synthetic tables. Signed
integer t denotes the trial at abs(t)-1 with the sign of t.
"""
from collections import Counter
from itertools import product
from math import prod


class Stop(Exception):
    pass


LEAF = {"a", "b", "c"}
S = (1, 1, 0, 3)
P = (0, 0, 3, 3)
LS = (4, 1, 2, 3, 4, 6, 6, 7)
LP = (0, 1, 2, 3, 0, 5, 5, 7)


def sign(h):
    return prod(1 if t > 0 else -1 for t in h)


def census(level):
    # Each block of stored replies in a row is in gate order.
    def keys(k, x, read):
        if k in LEAF:
            return ()
        if k == "root":
            pair = ("a", "a") if x in (0, 2) else (level, "a")
        elif k == 0:
            a = read("a")
            return a, read("c" if a[0] == 5 else "b")
        elif k == 1:
            pair = ("b", "a")
        elif x == 2:
            pair = ("a", "a")
        elif x == 0:
            pair = (k-1, k-2)
        else:
            pair = (k-2, k-1)
        return tuple(read(q) for q in pair)

    # Independent literal answer records from all complete leaf choices.
    truth = set()
    for a, b, c in product((4, 5, 6), repeat=3):
        f = {"a": (a,), "b": (b,), "c": (c,)}
        for k in [*range(level+1), "root"]:
            rows = tuple(keys(k, x, f.__getitem__) for x in (1, 1, 0))
            f[k] = (1, *rows)
        truth.add(f["root"])
    assert len(truth) == 15

    # Read one finite list, exposing the very first stop. The terminal
    # verifier tries unsigned names, and the signed test uses both ports.
    def replay(fields, signed, by_key=False):
        order, stack, table = [], [], {}
        spans = set()

        def read(k):
            if k in table:
                return table[k]
            if not by_key and len(order) == len(fields):
                raise Stop("request", k, None)
            t = fields[k] if by_key else fields[len(order)]
            order.append((k, t))
            stack.append(k)
            spans.add(tuple(stack))
            s, p = (LS, LP) if k in LEAF else (S, P)
            x = abs(t)-1
            assert 0 <= x < len(s) and (t > 0 or (signed and x))
            y, z = s[x], p[x]
            center = keys(k, x, read)
            if signed:
                u = y if t > 0 else z
                first = keys(k, u, read)
                if (p[u] if t > 0 else s[u]) == x:
                    raise Stop("match", k, -(u+1) if t > 0 else u+1)
                second = keys(k, z if t > 0 else y, read)
                if (s[z] if t > 0 else p[y]) != x:
                    raise Stop("match", k, -t)
                forward, back = (first, second) if t > 0 else (second, first)
            else:
                forward = keys(k, y, read)
                back = keys(k, z, read)
                if x == 0 or ((p[y] == x) == (s[z] == x)):
                    raise Stop("reject", k, None)
            stack.pop()
            table[k] = (x,) if k in LEAF else (x, center, forward, back)
            return table[k]

        try:
            event = ("answer", "root", read("root"))
        except Stop as stop:
            event = stop.args
        assert len(order) == len(fields) and len(dict(order)) == len(order)
        return event, order, spans

    def collect(signed):
        work = [()]
        events, paths, output = {}, set(), {}
        changes = Counter()
        while work:
            h = work.pop()
            event, order, spans = replay(h, signed)
            paths.update(spans)
            kind, k, value = event
            if kind == "request":
                limit = 8 if k in LEAF else 4
                work.extend(h+(t,) for t in range(1, limit+1))
                if signed:
                    work.extend(h+(-t,) for t in range(2, limit+1))
                events[h] = "request", h+(1,)
            elif kind == "match":
                saved = dict(order)
                saved[k] = value
                reverse, new, _ = replay(saved, True, by_key=True)
                assert dict(new) == saved and reverse == ("match", k, dict(order)[k])
                mate = tuple(t for _, t in new)
                events[h] = "match", mate
                at = list(dict(order)).index(k)
                assert new[:at] == order[:at] and new[at] == (k, value)
                if new[at+1:] != order[at+1:]:
                    changes["reordered"] += 1
                    # A bottom trial in the prefix cannot be suspended.
                    # The isolate reads this same key again at its centre.
                    if abs(value) == 3 and k not in LEAF and "a" in dict(order[:at]):
                        changes["isolate with a cached"] += 1
            else:
                if kind == "answer":
                    output[h] = value
                events[h] = kind, None
        assert set(output.values()) == truth and len(output) == len(truth)
        return events, paths, output, changes

    events, paths, output, changes = collect(True)
    _, unsigned_paths, _, _ = collect(False)
    assert paths == unsigned_paths
    assert changes["isolate with a cached"] and changes["reordered"]

    # Form the actual two proposals for each valid word.
    successor, predecessor = {}, {}
    for h, (kind, mate) in events.items():
        if h:
            assert events[h[:-1]][0] == "request"
        if kind == "match":
            assert events[mate] == ("match", h) and sign(mate) == -sign(h)
        first = h if not h else h[:-1] if h[-1] == 1 else h[:-1]+(-h[-1],)
        second = h if kind == "answer" else mate
        successor[h], predecessor[h] = (second, first) if sign(h) > 0 else (first, second)
    assert predecessor[()] == () != successor[()] and predecessor[successor[()]] == ()
    for h in events:
        out = predecessor[successor[h]] == h
        inc = successor[predecessor[h]] == h
        assert (out != inc) == (not h or h in output)
        assert out or inc
    assert Counter(map(sign, output)) == {1: 8, -1: 7}
    # Direct red/blue labels and a mixed low bit of the first leaf a.
    assert {c[0] >> 1 for c in truth} == {0}
    assert {c[1][1][0] >> 2 for c in truth} == {1}
    assert {c[1][1][0] % 2 for c in truth} == {0, 1}
    print("level", level, "valid lists", len(events), "stack shapes", len(paths),
          "height", max(map(len, paths)), "answers", len(output), dict(changes), flush=True)


if __name__ == "__main__":
    for size in (2, 3, 4):
        census(size)
