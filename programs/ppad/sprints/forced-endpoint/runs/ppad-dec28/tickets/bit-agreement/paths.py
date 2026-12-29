"""Finite checks of path closure and endpoint multiplicity before encoding."""
from itertools import product


def graph(s, p):
    edges = {(x, y) for x, y in enumerate(s) if p[y] == x}
    left = {x for x, y in edges}
    right = {y for x, y in edges}
    return edges, left - right, right - left


def splice(s, p, to_source, to_sink):
    # Evaluate the two port updates separately, as in the circuit.
    def a(x):
        return x != 0 and p[s[x]] == x and s[p[x]] != x

    def t(x):
        return p[s[x]] != x and s[p[x]] == x

    sf = tuple(y if t(x) and a(y) and to_sink[y] == x else s[x]
               for x, y in enumerate(to_source))
    pf = tuple(y if a(x) and t(y) and to_source[y] == x else p[x]
               for x, y in enumerate(to_sink))
    return sf, pf


def verify(s, p, m, n):
    edges, sources, sinks = graph(s, p)
    pairs = {(t, a) for t in sinks for a in sources - {0}
             if m[t] == a and n[a] == t}
    sf, pf = splice(s, p, m, n)
    assert pf[0] == 0 and sf[0] == s[0] != 0 and pf[sf[0]] == 0
    assert graph(sf, pf) == (
        edges | pairs, sources - {a for t, a in pairs}, sinks - {t for t, a in pairs})
    return pairs


def short(s, p, length):
    m = n = tuple(range(len(s)))
    for _ in range(length):
        m = tuple(p[x] if s[p[x]] == x else x for x in m)
        n = tuple(s[x] if p[s[x]] == x else x for x in n)
    return verify(s, p, m, n)


def small():
    vertices = range(4)
    count = hints = bounds = 0
    for s in product(vertices, repeat=4):
        if not s[0]:
            continue
        for tail in product(vertices, repeat=3):
            p = (0, *tail)
            if p[s[0]]:
                continue
            count += 1
            edges, sources, sinks = graph(s, p)
            # Only values on the designated kinds of endpoints are consulted.
            slots = [*sinks, *(sources - {0})]
            for values in product(vertices, repeat=len(slots)):
                m = list(vertices)
                n = list(vertices)
                for x, y in zip(slots, values):
                    (m if x in sinks else n)[x] = y
                verify(s, p, m, n)
                hints += 1
            # With four vertices each detached nontrivial path is one edge.
            for length in range(4):
                wanted = {(t, a) for a, t in edges if a in sources - {0} and t in sinks}
                assert short(s, p, length) == (wanted if length else set())
                bounds += 1
    print(count, "proposal pairs,", hints, "hint pairs,", bounds, "length tests")


def longer():
    # Two source-path lengths, alternating detached colours, one directed cycle.
    for path in ((0, 1), (0, 2, 3, 9)):
        s, p = list(range(16)), list(range(16))
        for chain in (path, (8, 4, 10), (5, 11), (6, 7, 6)):
            for x, y in zip(chain, chain[1:]):
                s[x], p[y] = y, x
        assert short(s, p, 0) == set()
        assert short(s, p, 1) == {(11, 5)}
        for length in (2, 3, 16):
            assert short(s, p, length) == {(11, 5), (10, 8)}
    print("both primary colours, unequal detached lengths and a cycle checked")


def multiply():
    count = 0
    # Includes a cycle, an isolated word, and a detached path.
    for u, a, t in ((4, 5, 6), (1, 2, 3), (1, 4, 5)):
        s, p = list(range(8)), list(range(8))
        v, w, isolated, _ = sorted(set(range(8)) - {0, u, a, t})
        for x, y in ((0, u), (a, t), (v, w), (w, v)):
            s[x], p[y] = y, x
        s[isolated], p[isolated] = 0, 0
        for q in (0, 1, 2, 3, 4, 7, 8, 13):
            size = 1 << max(1, q.bit_length())
            sf, pf = [], []
            # Word order is index, tag, side, original input.
            for j, tag, side, x in product(range(size), range(2), range(2), range(8)):
                k = len(sf)
                endpoint = x != 0 and ((s[p[x]] == x) != (p[s[x]] == x))
                if not tag and not j and not side:
                    sf.append(s[x])
                    pf.append(p[x])
                elif tag and j < q and endpoint:
                    sf.append(k | 8)
                    pf.append(k & ~8)
                else:
                    sf.append(k)
                    pf.append(k)
            _, sources, sinks = graph(sf, pf)
            assert pf[0] == 0 and sf[0] == u and pf[u] == 0
            projected = sorted(x % 8 for x in (sources - {0}) | sinks)
            assert projected == sorted([u, a, t] * (2 * q + 1))
            count += 1
    print(count, "multiplicity tests including zero and unused indices")


if __name__ == "__main__":
    small()
    longer()
    multiply()
