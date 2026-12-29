"""Finite comparison of nested edge copies and the flat two-port rules."""
from collections import Counter
from itertools import product


def raw_tables():
    for width in (1, 2):
        alphabet = range(1 << width)
        for s in product(alphabet, repeat=len(alphabet)):
            if not s[0]:
                continue
            for p in product(alphabet, repeat=len(alphabet)):
                if p[0] == p[s[0]] == 0:
                    yield s, p


def mutual(g):
    s, p = g
    return {(x, y) for x, y in enumerate(s) if p[y] == x}


def weights(edges, root):
    net = Counter(y for x, y in edges)
    net.subtract(x for x, y in edges)
    assert net[root] == -1
    return {x: a for x, a in net.items() if x != root and a}


def declared(size, edges, isolate):
    """Self defaults except for an isolated word with spurious proposals."""
    s, p = list(range(size)), list(range(size))
    for x, y in edges:
        s[x], p[y] = y, x
    s[isolate] = p[isolate] = 0
    return s, p


def nested(graphs):
    edges = mutual(graphs[0])
    if len(graphs) == 1:
        return {((x,), (y,)) for x, y in edges}
    tail = nested(graphs[1:])
    zero = (0,) * (len(graphs) - 1)
    result = {((x,) + zero, (y,) + zero) for x, y in edges}
    for x, orientation in weights(edges, 0).items():
        for a, b in tail:
            u, v = (x,) + a, (x,) + b
            result.add((u, v) if orientation > 0 else (v, u))
    return result


def flat(graphs, x):
    """Compute S and P from exclusive prefix and suffix scans."""
    n = len(graphs)
    blank = [True] * (n + 1)
    for i in reversed(range(n)):
        blank[i] = blank[i + 1] and x[i] == 0
    valid, reverse = True, False
    nxt, prev = list(x), list(x)
    writes = [0, 0]
    for i, ((s, p), w) in enumerate(zip(graphs, x)):
        out, inc = p[s[w]] == w, s[p[w]] == w
        if valid and blank[i + 1]:
            forward, backward = (inc, out) if reverse else (out, inc)
            if forward:
                nxt[i] = p[w] if reverse else s[w]
                writes[0] += 1
            if backward:
                prev[i] = s[w] if reverse else p[w]
                writes[1] += 1
        valid &= w != 0 and (out != inc)
        reverse ^= w != 0 and out and not inc
    assert max(writes) <= 1
    return tuple(nxt), tuple(prev)


def verify(graphs):
    """Test full proposal pairs, not just endpoint counts."""
    zero = (0,) * len(graphs)
    vs = list(product(*(range(len(s)) for s, p in graphs)))
    maps = {v: flat(graphs, v) for v in vs}
    s0, p0 = maps[zero]
    assert p0 == zero != s0 and maps[s0][1] == zero
    actual = {(v, s) for v, (s, p) in maps.items() if maps[s][1] == v}
    original = nested(graphs)
    touched = {v for edge in original for v in edge}
    assert actual == original | {(v, v) for v in vs if v not in touched}
    result = weights(actual, zero)
    factors = [weights(mutual(g), 0) for g in graphs]
    expected = {(): 1}
    for w in factors:
        expected = {xs + (x,): a * b for xs, a in expected.items() for x, b in w.items()}
    assert result == expected
    return result, factors


def label_check(answers, factors, n1, n2):
    """All binary functions of first-bit labels, signed and unsigned."""
    def tally(w, n):
        return Counter((int(x >= n // 2), a) for x, a in w.items())

    left, right = tally(factors[0], n1), tally(factors[1], n2)
    profile = Counter((2 * (x >= n1 // 2) + (y >= n2 // 2), a)
                      for (x, y), a in answers.items())
    sides = Counter()
    for table in range(16):
        expected = Counter()
        actual = Counter()
        for (x, a), r in left.items():
            for (y, b), s in right.items():
                expected[table >> (2 * x + y) & 1, a * b] += r * s
        for (i, sign), multiplicity in profile.items():
            actual[table >> i & 1, sign] += multiplicity
        assert actual == expected
        sides[len({b for b, sign in actual})] += 1
    return sides


def main():
    # Once a test bit is false its raw word cannot be selected. Keep one
    # representative per normalized graph after checking this invariant.
    reps = {}
    count = 0
    for g in raw_tables():
        count += 1
        key = (len(g[0]), frozenset(mutual(g)))
        prior = reps.setdefault(key, g)
        for x in range(key[0]):
            assert flat([g], (x,)) == flat([prior], (x,))
    checks = Counter()
    for a, b in product(reps.values(), repeat=2):
        checks.update(label_check(*verify([a, b]), len(a[0]), len(b[0])))
    print(count, "raw graphs,", len(reps), "normalized,", len(reps)**2, "ordered pairs")
    print(sum(checks.values()), "binary tables tested,", checks[1], "constant on support,",
          checks[2], "mixed")

    a = declared(8, [(0, 1), (2, 4), (3, 5), (5, 3)], 6)
    b = declared(8, [(0, 4), (5, 6), (1, 2), (2, 1)], 7)
    answers, factors = verify([a, b])
    assert Counter(answers.values()) == {1: 5, -1: 4}
    assert label_check(answers, factors, 8, 8) == {1: 8, 2: 8}
    assert len(verify([a, b, a, b])[0]) == 81
    assert len(verify([a, a, a])[0]) == 27
    # Leaving the copy forward at the detached source 2 would give
    # two different outgoing edges there.
    assert (2, 4) in mutual(a) and (0, 4) in mutual(b)
    assert ((2, 0), (4, 0)) in nested([a, b])
    assert ((2, 4), (2, 0)) in nested([a, b])
    print("Detached paths, two-cycles, loops, isolates and repeats passed.")


if __name__ == "__main__":
    main()
