"""Finite incidence audit on one three-bit caller, with two inner presentations.

All truth tables and all legal certificates are specified or enumerated here.
A signed name x has magnitude x+1. A positive trial has positive sign.
"""
from collections import Counter
from itertools import product
from math import prod


def row(x, f):
    # Three gates. Repeated keys can occur both within and across rows.
    u = x % 3
    v = (x // 2 + f[u] - 4) % 3
    transcript = tuple((q, f[q]) for q in (u, v, 0))
    a, b = (6, 4) if f[0] == 5 else (4, 6)
    s = (a, 0, 3, 2, 4, b, 6, 7)
    p = (0, 2, 3, 2, 0 if a == 4 else 5, 5, 0 if a == 6 else 5, 7)
    return s[x], p[x], transcript


def fixed_certificate(x, f):
    s, p, centre = row(x, f)
    return (x, centre + row(s, f)[2] + row(p, f)[2])


def trial(t, f):
    x = abs(t)-1
    s, p, visits = row(x, f)
    first = s if t > 0 else p
    second = p if t > 0 else s
    a, b, trace = row(first, f)
    visits += trace
    if (b if t > 0 else a) == x:
        peer = -(first+1) if t > 0 else first+1
    else:
        a, b, trace = row(second, f)
        visits += trace
        peer = None if (a if t > 0 else b) == x else -t
    return peer, tuple(dict.fromkeys(q for q, _ in visits))


def audit(extra):
    # Incidences in the inner control 0 -> 4, 5 -> 6 and four loops.
    # Base unmatched signed trials are +4, -5 and +6 (before offset).
    matches = [(1, -5), (6, -7)] + [(z, -z) for z in (2, 3, 4, 8)]
    decode = {5: 4, -6: 5, 7: 6}
    if extra:
        # Control with non-surjective original decoder and extra pairs.
        decode = {t: 4 for t in decode}
        for w in range(8):
            t = w+9
            if w in (4, 5, 6):
                decode[t] = decode[-t] = w
            else:
                matches.append((t, -t))
    outer_trials = tuple(range(1, 9)) + tuple(range(-8, -1))
    legal = set()
    for f in product((4, 5, 6), repeat=3):
        rows = [row(x, f) for x in range(8)]
        assert rows[0][1] == rows[rows[0][0]][1] == 0 != rows[0][0]
        exact = {x for x, (s, p, _) in enumerate(rows) if x and
                 ((rows[s][1] == x) != (rows[p][0] == x))}
        assert exact == {4, 5, 6}
        legal.update(fixed_certificate(x, f) for x in exact)

    # Enumerate the whole finite family of trial tables independently.
    second = {(): (1,)}
    output = {}
    pending = {}
    reordered = set()
    isolates = set()

    def record(h, v):
        assert second.setdefault(h, v) == v

    for signed in product(decode, repeat=3):
        f = tuple(decode[t] for t in signed)
        for t in outer_trials:
            peer, order = trial(t, f)
            h = (t,)
            for q in order:
                assert pending.setdefault(h, q) == q
                record(h, h+(1,))
                h += (signed[q],)
            if peer is None:
                cert = fixed_certificate(abs(t)-1, f)
                assert {q for q, _ in cert[1]} == set(order)
                assert output.setdefault(h, cert) == cert
                record(h, None)
            else:
                back, reverse = trial(peer, f)
                assert back == t and set(order) == set(reverse)
                if reverse != order:
                    reordered.add(h)
                if abs(t) == 2:
                    assert peer == -t
                    isolates.add(h)
                record(h, (peer,) + tuple(signed[q] for q in reverse))
    for prefix in pending:
        for a, b in matches:
            record(prefix+(a,), prefix+(b,))
            record(prefix+(b,), prefix+(a,))

    # Validate both incidences at every name, including disconnected ones.
    def weight(h):
        return prod(1 if t > 0 else -1 for t in h)

    def first(h):
        return h[:-1] if h[-1] == 1 else h[:-1]+(-h[-1],)

    flow = Counter()
    for h, dest in second.items():
        if h:
            u = first(h)
            assert u in second
            if h[-1] == 1:
                assert second[u] == h and weight(u) == weight(h)
            else:
                assert first(u) == h and weight(u) == -weight(h)
        if dest is None:
            assert h in output
        else:
            assert dest in second
            if not h or h in pending:
                assert first(dest) == h and weight(dest) == weight(h)
            else:
                assert second[dest] == h and weight(dest) == -weight(h)
        if h:
            flow[h] += weight(h)
        if dest is not None:
            flow[h] -= weight(h)
    assert flow[()] == -1
    assert {h for h in flow if flow[h] and h} == set(output)
    assert sum(flow.values()) == 0
    assert set(output.values()) == legal
    assert reordered and isolates
    if extra:
        assert len(output) > len(legal)
    else:
        assert len(output) == len(legal)
    print("extra", extra, "vertices", len(second), "reordered", len(reordered),
          "isolate trials", len(isolates), "answers", len(output),
          "certificates", len(legal), "sinks", sum(flow[h] > 0 for h in output))


if __name__ == "__main__":
    audit(False)
    audit(True)
