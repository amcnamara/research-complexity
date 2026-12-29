"""Finite mutual-edge checks for the two sharp examples in hour three."""
from itertools import product

VERTICES = range(8)
BITS = range(2)


def two(word):
    a, b = word
    A = (1, 5)
    D = ((2, 6), (7, 3))
    s, p = list(VERTICES), list(VERTICES)
    s[0] = A[a]
    for i in BITS:
        p[A[i]] = 0
        s[A[i]] = D[i][b]
        for j in BITS:
            if i == a:
                p[D[i][j]] = A[i]
    return s, p


def three(word, mask):
    a, b, c = (x ^ y for x, y in zip(word, mask))
    phase = (sum(mask) % 2) << 2
    A, B, C = [[v ^ phase for v in pair] for pair in ((5, 1), (2, 6), (7, 3))]
    s, p = list(VERTICES), list(VERTICES)
    s[0] = A[a]
    for i in BITS:
        p[A[i]] = 0
    s[A[a]] = B[1 - a]
    p[B[b]] = A[1 - b]
    s[B[b]] = C[b]
    p[C[c]] = B[c]
    return s, p


def inspect(word, s, p):
    assert p[0] == 0 and s[0] != 0 and p[s[0]] == 0
    sinks, sources = set(), set()
    for v in range(1, 8):
        incoming, outgoing = s[p[v]] == v, p[s[v]] == v
        if incoming != outgoing:
            (sinks if incoming else sources).add(v)
    assert len(sinks) == 1 + len(sources)
    correct = {v for v in VERTICES if v >> 2 == sum(word) % 2}
    net = len(sinks & correct) - len(sources & correct)
    good = not sources and sinks <= correct
    return good, net, len(sources)


def check(width, graph):
    inputs = list(product(BITS, repeat=width))
    tables = {x: graph(x) for x in inputs}
    # For each fixed vertex and proposal count essential block parities.
    for side, v in product(BITS, VERTICES):
        def output(x):
            return tables[x][side][v]
        assert sum(any(output(x) != output(x[:j] + (1 - x[j],) + x[j+1:])
                       for x in inputs) for j in range(width)) <= 1
    return {x: inspect(x, *tables[x]) for x in inputs}


def main():
    exact = check(2, two)
    assert all(value == (True, 1, 0) for value in exact.values())
    masks = list(product(BITS, repeat=3))
    trials = {m: check(3, lambda x: three(x, m)) for m in masks}
    for m in masks:
        row = trials[m]
        assert sum(2 * net - 1 for _, net, _ in row.values()) == 0
        for x in masks:
            equal = len({a ^ b for a, b in zip(x, m)}) == 1
            assert row[x] == ((False, -1, 1) if equal else (True, 1, 0))
    for x in masks:
        assert sum(trials[m][x][0] for m in masks) == 6
        assert sum(max(0, -trials[m][x][1]) for m in masks) == 2
    print("4 exact pairs, 64 masked triples, 6 successes and 2 excess units per input")


if __name__ == "__main__":
    main()
