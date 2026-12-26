"""Adversarial finite checks of the public reports, independent of parent code."""

from collections import Counter
from itertools import product


def charges():
    counts = Counter()
    patterns = set()
    for n in range(1, 5):
        vertices = range(n)
        for s, p in product(product(vertices, repeat=n), repeat=2):
            arcs = {(u, v) for u in vertices for v in vertices if s[u] == v and p[v] == u}
            sinks = set(vertices) - {u for u, _ in arcs}
            sources = set(vertices) - {v for _, v in arcs}
            counts["pairs"] += 1
            counts["raw count fails"] += len(sinks) - len(sources - {0}) != 1
            total = 0
            for v in vertices:
                # Local evaluation by three reports, no global information.
                incoming = s[p[v]] == v
                outgoing = p[s[v]] == v
                patterns.add((v == 0, incoming, outgoing))
                z = (v == 0) + incoming - outgoing
                required = v in sinks or ((v in sources) != (v == 0))
                assert not z or required
                assert -1 <= z <= 2
                counts["double"] += z == 2
                total += z
            assert total == 1
    assert len(patterns) == 8 and counts["double"] and counts["raw count fails"]
    print("directed", dict(counts))


def port_tests():
    """Supply one dummy external neighbor to each live port."""
    seen = Counter()
    for bits in product((0, 1), repeat=3):
        live = [i for i, bit in enumerate(bits) if bit]
        g = bits[2] - bits[0] - bits[1]
        for mode in ("left", "right", "undirected"):
            seen[mode] += 1
            if mode == "undirected":
                paired = live + ([3] if len(live) % 2 else [])
                starts, ends = paired[::2], paired[1::2]
            else:
                starts = [v for v in live if (v == 2) == (mode == "left")]
                ends = [v for v in live if v not in starts]
                short = starts if len(starts) < len(ends) else ends
                short.extend(range(3, 3 + abs(g)))
            assert len(starts) == len(ends)
            unused = sorted(set(range(6)) - set(starts + ends))
            arcs = [(v + 6, v) if v in starts else (v, v + 6) for v in live]
            paths = [[s, *(unused if i == 0 else []), t]
                     for i, (s, t) in enumerate(zip(starts, ends))]
            for path in paths or [unused + [unused[0]]]:
                arcs.extend(zip(path, path[1:]))
            assert len({frozenset(e) for e in arcs}) == len(arcs)
            inc, out = Counter(t for _, t in arcs), Counter(s for s, _ in arcs)
            assert all(1 <= inc[v] + out[v] <= 2 for v in range(6))
            bad = [v for v in range(6) if inc[v] + out[v] != 2]
            assert all(v >= 3 and g for v in bad)
            if mode == "undirected":
                assert len(bad) == g % 2
            else:
                assert all(max(inc[v], out[v]) == 1 for v in range(6))
                assert sum(inc[v] - out[v] for v in bad) == (g if mode == "left" else -g)
                assert len(bad) == abs(g)
    print("port tables", dict(seen))


def cascade(step, bits, extra):
    # Intervals 0 and 1 are singletons, 2 is their union, 3..5 are collectors.
    w = len(step) - 1
    count = w + 1 + 4 + 1
    top = w + count + 1
    level = [6 if bit else 1 + (i == 2) for i, bit in enumerate(bits)] + [5, 4, 3]
    # Target ports are ordered in advance. In particular a collector may
    # have both its own true interval and the previous collector entering.
    ports = [(2,), (2,), (5,), (0,), (1, 3), (2, 4)]
    target = [3 if bits[0] else None, 4 if bits[1] else None,
              5 if bits[2] else next((i for i in (0, 1) if not bits[i]), None),
              4, 5, None if bits[2] else 2]
    truth = [i is None for i in step] + [
        not bits[0], not bits[1], bits[0] and bits[1] and not bits[2], bits[2], extra
    ]
    legal = {t for t in range(count) if truth[t]}
    vertices = [(a, j, i) for a in range(6) for j in range(top + 1) for i in range(w + j)]
    vertices += [(0, top + h, 2*w + 1 + t) for h in (1, 2) for t in range(count)]
    root = (0, top, 2*w)
    assert len(set(vertices)) == 6*((top + 1)*w + top*(top + 1)//2) + 2*count

    def name(a, j, i):
        if j > top:
            return i - 2*w - 1
        if j == 0:
            return w + 1 + min(a, 3)
        return min(i, w)

    def succ(a, j, i):
        if j > top:
            if j == top + 1 and truth[name(a, j, i)]:
                return None
            return a, j - 1, i
        if j:
            u = step[i] if i <= w else i - 1
            return None if u is None else (a, j - 1, u)
        u = target[a]
        if u is not None:
            return u, top, w * ports[u].index(a) + i
        return None

    def pred(a, j, i):
        if j < top:
            if i >= w:
                return a, j + 1, i + 1
            return (a, j + 1, step.index(i)) if i in step else None
        if j > top:
            return None if j == top + 2 else (0, j + 1, i)
        if i < 2*w:
            b, r = divmod(i, w)
            if b < len(ports[a]):
                v = ports[a][b]
                if target[v] == a:
                    return v, 0, r
        elif a == 0 and i > 2*w and not truth[i - 2*w - 1]:
            return 0, top + 1, i
        return None

    height = {v: level[v[0]]*(top + 3) + v[1] for v in vertices}
    s = {v: succ(*v) or v for v in vertices}
    p = {v: pred(*v) or v for v in vertices}
    arcs = {(v, u) for v, u in s.items() if p[u] == v and height[v] > height[u]}
    assert arcs == {(v, u) for v, u in s.items() if v != u}
    assert arcs == {(v, u) for u, v in p.items() if v != u}
    sinks = set(vertices) - {v for v, _ in arcs}
    sources = set(vertices) - {u for _, u in arcs}
    assert root in sources - sinks
    assert {name(*v) for v in sinks} == {name(*v) for v in sinks - sources} == legal
    return len(vertices), len(sinks), len(sinks & sources)


def rows():
    totals = Counter()
    for w in (1, 2):
        for step in product([None, *range(w)], repeat=w + 1):
            used = [i for i in step if i is not None]
            if len(set(used)) != len(used):
                continue
            for word in product((0, 1), repeat=4):
                size, sinks, isolated = cascade(step, word[:3], word[3])
                totals.update(cases=1, vertices=size, sinks=sinks, isolated=isolated)
    assert totals["isolated"] > 0
    print("rows", dict(totals))


if __name__ == "__main__":
    charges()
    port_tests()
    rows()
