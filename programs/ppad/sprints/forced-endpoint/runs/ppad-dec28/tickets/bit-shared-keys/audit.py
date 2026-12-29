"""Incidence census for the two fixed examples in replay.md.

This is a finite check from enumerated complete tables. It has no graph
input. A signed trial of name x is represented by +(x+1) or -(x+1).
"""
from collections import Counter
from itertools import product
from math import prod

BOTTOM = (4, 5, 6)
SIGNS = {4: 5, 5: -6, 6: 7}
PAIRS = [(1, -5), (6, -7)] + [(i, -i) for i in (2, 3, 4, 8)]
CHILDREN = ("A", "B")


def trials(n):
    return tuple(range(1, n+1)) + tuple(range(-n, -1))


def weight(h):
    return prod(1 if t > 0 else -1 for t in h)


def rows(n, edges, queries, isolated=False):
    s, p = list(range(n)), list(range(n))
    for x, y in edges:
        s[x], p[y] = y, x
    if isolated:
        s[1], p[1] = 2, 3
    assert p[0] == p[s[0]] == 0 != s[0]
    return tuple((s[x], p[x], queries(x)) for x in range(n))


def endpoint_names(j):
    return [x for x, (y, z, _) in enumerate(j) if x and
            ((j[y][1] == x) != (j[z][0] == x))]


def signed_rows(j):
    """All trial tests under a fixed completion, including matched trials."""
    result = {}
    for t in trials(len(j)):
        x = abs(t)-1
        y, z, keys = j[x]
        first, second = (y, z) if t > 0 else (z, y)
        keys += j[first][2]
        if j[first][int(t > 0)] == x:
            mate = -(first+1) if t > 0 else first+1
        else:
            keys += j[second][2]
            mate = None if j[second][int(t < 0)] == x else -t
        result[t] = mate, tuple(dict.fromkeys(keys))
    for t, (m, keys) in result.items():
        if m is not None:
            assert result[m][0] == t and t*m < 0
            assert set(result[m][1]) == set(keys)
    assert sorted(abs(t)-1 for t, (m, _) in result.items() if m is None) == endpoint_names(j)
    return result


def schedule(j, x):
    y, z, keys = j[x]
    return keys + j[y][2] + j[z][2]


def child(q, f, stress):
    def queries(x):
        if q == "B":
            return ("b", "a")
        if stress and x in (1, 2, 3):
            return ({1: "a", 2: "d", 3: "c"}[x], "a")
        return ("a", "c" if f["a"] == 5 else "b")

    if not stress:
        return rows(4, [(0, 1)], queries)
    detached = f["a"] != 5 if q == "A" else f["b"] == 6
    edges = [(0, 4), (2, 3), (3, 2)] + ([(5, 6)] if detached else [])
    return rows(8, edges, queries, True)


def outer(g, stress):
    if not stress:
        target = 1 if g["A"][1][0] == g["B"][1][1] else 2
        return rows(4, [(0, target)], lambda x: ("A", "B") if x == 0 else ("B", "A"))

    def queries(x):
        if x in (1, 2):
            return ("A", "A")
        if x == 3:
            return ("B", "B")
        if x in (5, 6):
            return ("A", "B" if g["A"][0] == 4 else "A")
        return ("A", "B") if x == 0 else ("B", "A")

    edges = [(0, 4), (2, 3), (3, 2)] + ([(5, 6)] if g["A"][0] == 5 else [])
    return rows(8, edges, queries, True)


def audit(stress):
    # Keys a,b,c,d are alpha,beta,gamma,delta. These dictionaries are
    # records for the census. Only the signed integer tuple names a vertex.
    keys = "abcd" if stress else "abc"
    n = 8 if stress else 4
    event, output, expected = {}, {}, set()
    changes, child_suffix, ownership = set(), set(), set()
    partial = Counter()

    def log(h, kind, data):
        assert event.setdefault(h, (kind, data)) == (kind, data)

    def register(fields, kind, data):
        h = ()
        for key, t in fields:
            log(h, "request", key)
            h += (t,)
        log(h, kind, data)
        return h

    def strip(fields):
        return tuple(t for _, t in fields)

    for values in product(BOTTOM, repeat=len(keys)):
        f = dict(zip(keys, values))
        graphs = {q: child(q, f, stress) for q in CHILDREN}
        tests = {q: signed_rows(graphs[q]) for q in CHILDREN}
        names = [endpoint_names(graphs[q]) for q in CHILDREN]
        answer_sign = {q: {abs(t)-1: t for t, (m, _) in tests[q].items() if m is None}
                       for q in CHILDREN}

        # Use each fixed legal child assignment. Full certificates are
        # computed from the literal verification schedule, independently
        # of the signed order used in a list.
        for xs in product(*names):
            g = {q: (x, tuple(f[k] for k in schedule(graphs[q], x)))
                 for q, x in zip(CHILDREN, xs)}
            u = outer(g, stress)
            truth = {x: (x, tuple(g[q] for q in schedule(u, x))) for x in endpoint_names(u)}
            expected.update(truth.values())
            top = signed_rows(u)
            chosen = {q: answer_sign[q][g[q][0]] for q in CHILDREN}

            def add(fields, q, t):
                supplied = {key for key, _ in fields}
                suffix = [(k, SIGNS[f[k]]) for k in tests[q][t][1] if k not in supplied]
                return fields + [(q, t)] + suffix

            def complete(t):
                fields = [("outer", t)]
                owners = {}
                for q in top[t][1]:
                    fields = add(fields, q, chosen[q])
                    for k in tests[q][chosen[q]][1]:
                        owners.setdefault(k, q)
                return fields, owners

            for t, (m, order) in top.items():
                # Stop at any matched child instead of completing it.
                before = [("outer", t)]
                for q in order:
                    for v, (other, _) in tests[q].items():
                        if other is None:
                            continue
                        left, right = add(before, q, v), add(before, q, other)
                        h = register(left, "child", strip(right))
                        if [k for k, _ in left] != [k for k, _ in right]:
                            changes.add(h)
                            if len(before) > 1:
                                child_suffix.add(h)
                    before = add(before, q, chosen[q])
                fields, old = complete(t)
                if m is not None:
                    peer, new = complete(m)
                    h = register(fields, "outer", strip(peer))
                    assert set(old) == set(new)
                    if old != new:
                        ownership.add(h)
                else:
                    cert = truth[abs(t)-1]
                    h = register(fields, "answer", None)
                    assert output.setdefault(h, cert) == cert
                    partial[cert] += 1

    # Every endpoint triple can also stop early at a matched bottom
    # trial. Check that every request has *all* legal extensions.
    requests = {h: k for h, (kind, k) in event.items() if kind == "request"}
    for h, k in requests.items():
        if k in keys:
            for t, v in PAIRS:
                log(h+(t,), "bottom", h+(v,))
                log(h+(v,), "bottom", h+(t,))
    for h, k in requests.items():
        assert all(h+(t,) in event for t in trials(8 if k in keys else n))

    def first(h):
        return h[:-1] if h[-1] == 1 else h[:-1]+(-h[-1],)

    balances = Counter()
    for h, (kind, v) in event.items():
        if h:
            assert h[:-1] in requests
            k = requests[h[:-1]]
            assert h[-1] in trials(8 if k in keys else n)
            a = first(h)
            assert a in event
            if h[-1] != 1:
                assert first(a) == h and weight(a) == -weight(h)
            else:
                assert a in requests and weight(a) == weight(h)
            balances[h] += weight(h)
        if kind == "request":
            assert first(h+(1,)) == h and weight(h+(1,)) == weight(h)
        elif kind == "answer":
            assert h in output
            continue
        else:
            assert event[v] == (kind, h) and weight(v) == -weight(h)
        balances[h] -= weight(h)

    assert balances[()] == -1 and sum(balances.values()) == 0
    assert {h for h in balances if h and balances[h]} == set(output)
    assert len(output) == len(expected) and set(output.values()) == expected
    # Test the actual inverse equations on the finite history graph.
    # Defaulting a missing proposal to self must not add a mutual loop.
    successor, predecessor = {}, {}
    for h, (kind, partner) in event.items():
        one = first(h) if h else h
        two = h+(1,) if kind == "request" else h if kind == "answer" else partner
        successor[h], predecessor[h] = (two, one) if weight(h) == 1 else (one, two)
    assert predecessor[()] == () != successor[()] and predecessor[successor[()]] == ()
    for h in event:
        outgoing = predecessor[successor[h]] == h
        incoming = successor[predecessor[h]] == h
        assert (outgoing != incoming) == (not h or h in output)
        assert int(incoming)-int(outgoing) == balances[h]
        assert outgoing or incoming
    assert ownership and (not stress or child_suffix)
    if not stress:
        # At +0, A sees alpha=4 then beta=5. At -1, B sees beta
        # then alpha. Keeping the bottom sequence instead of the keys
        # makes A request gamma, so this is no longer an outer match.
        original = (1, 2, 5, -6, 2)
        correct = (-2, 2, -6, 5, 2)
        stale = (-2, 2, 5, -6, 2)
        assert event[original] == ("outer", correct)
        assert event[stale] == ("request", "c")
    else:
        # The row at +4 begins with B at +4, beta=alpha=4.
        # A's isolated +1 tests delta before gamma. Its mate keeps
        # that B prefix and reverses just these two fresh discoveries.
        left = (5, 5, 5, 5, 2, 5, -6)
        right = (5, 5, 5, 5, -2, -6, 5)
        assert left in child_suffix and event[left] == ("child", right)
    labels = Counter(c[0] for c in output.values())
    if stress:
        # First bit is constant red. The low bit is a separate mixed control.
        assert labels == {4: 45, 5: 6, 6: 6}
        assert {x >> 2 for x in labels} == {1} and {x % 2 for x in labels} == {0, 1}
        assert Counter(map(weight, output)) == {1: 29, -1: 28}
    else:
        assert labels == {1: 15}
    print("stress", stress, "vertices", len(event), "matches and stops",
          dict(Counter(kind for kind, _ in event.values())))
    print("ownership changes", len(ownership), "child reorderings", len(changes),
          "after another child", len(child_suffix))
    print("completed choices with endpoint", partial.total(), "distinct records",
          len(expected), "outer labels", dict(labels), "signs", dict(Counter(map(weight, output))))


if __name__ == "__main__":
    audit(False)
    audit(True)
