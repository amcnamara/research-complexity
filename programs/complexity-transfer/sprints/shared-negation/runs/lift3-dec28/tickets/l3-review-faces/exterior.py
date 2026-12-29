"""Finite controls for the socket restriction. No asymptotic hardness assumed."""
from collections import Counter
from itertools import product
from math import isqrt


def bits(n):
    return product((0, 1), repeat=n)


def stress_boundary():
    # A seven-cycle with a chord. The two removed sockets are nonadjacent,
    # and socket 0 carries the original unit. The remainder is a five-node tree.
    nodes = range(7)
    erased = (0, 3)
    component = [v for v in nodes if v not in erased]
    edges = [(i, i+1) for i in range(6)] + [(0, 6), (2, 5)]
    inside = [e for e in edges if not set(e).intersection(erased)]
    outside = [e for e in edges if e not in inside]
    star = {v: [e for e in edges if v in e] for v in nodes}
    tuples = {v: list(bits(len(star[v]))) for v in nodes}
    assert len(inside) == len(outside) == 4
    fibers = Counter()
    coherent = columns = pairs = singleton = 0
    for boundary in bits(len(outside)):
        fixed = dict(zip(outside, boundary))
        # Keep only tuples matching the exposed addresses at the boundary.
        compatible = {
            v: [row for row in tuples[v]
                if all(e in inside or fixed[e] == x for e, x in zip(star[v], row))]
            for v in nodes
        }
        for signs in bits(2):
            exterior = {v: tuples[v] if high else compatible[v]
                        for v, high in zip(erased, signs)}
            upper = {**exterior, **{v: tuples[v] for v in component}}
            for values in bits(len(inside)):
                labels = {**fixed, **dict(zip(inside, values))}
                row = {v: tuple(labels[e] for e in star[v]) for v in nodes}
                for v in nodes:
                    assert row[v] in upper[v] and row[v] in compatible[v]
                signature = tuple(tuple(row[v][j] for j, e in enumerate(star[v])
                                        if e in inside) for v in component)
                fibers[boundary, signs, signature] += 1
                coherent += 1
            for root in component:
                # Moving the auxiliary unit from 0 along the cycle changes
                # both entries on a path, preserving the original public unit.
                path = {(i, i+1) for i in range(root)}
                for table in product(tuple(bits(2)), repeat=len(inside)):
                    raw = dict(zip(inside, table))
                    adjusted = {e: tuple(bit ^ (e in path)
                                         for bit in raw.get(e, (0, 0))) for e in edges}
                    column = exterior.copy()
                    for v in component:
                        column[v] = [
                            row for row in compatible[v]
                            if sum(raw[e][x] for e, x in zip(star[v], row)
                                   if e in inside) % 2 == (v == root)
                        ]
                    for v in nodes:
                        assert set(column[v]) <= set(upper[v])
                        for row in column[v]:
                            assert sum(adjusted[e][x] for e, x in zip(star[v], row)) % 2 == (v == 0)
                            pairs += 1
                    columns += 1
                    singleton += int(len(star[root]) - sum(e in outside for e in star[root]) == 1)
    assert len(fibers) == 2**(len(edges)+len(erased)) and set(fibers.values()) == {1}
    print("Rows, columns, columns with leaf charge, allowed tuples:",
          coherent, columns, singleton, pairs)


def history():
    # One switch decides which later position pays for a four-leaf formula.
    # Each branch description can be wrong off its own positive history.
    words = list(bits(5))

    def observed(x):
        a, b, c, d, e = x
        return (a, (1-a) & ((b & c) | (d & e)), a & ((b | c) & (d | e)))

    def branch(h):
        if not h:
            return 1, lambda x: x[0]
        if len(h) == 1 and not h[0]:
            return 4, lambda x: (x[1] & x[2]) | (x[3] & x[4])
        if len(h) == 2 and h[0]:
            return 4, lambda x: (x[1] | x[2]) & (x[3] | x[4])
        return 0, lambda _: 0

    prices = {}
    for x in words:
        prices[x] = []
        for i, truth in enumerate(observed(x)):
            cost, f = branch(observed(x)[:i])
            assert f(x) == truth
            prices[x].append(isqrt(cost))
    cap = max(map(sum, prices.values()))
    assert cap == 3 and sum(map(max, zip(*prices.values()))) == 5

    def visit(face, i, spent):
        if i == 3:
            assert len({observed(x) for x in face}) == 1
            assert all(spent <= sum(prices[x]) <= cap for x in face)
            return 1
        paths = 0
        history_set = {observed(x)[:i] for x in face}
        assert len(history_set) == 1
        leaves, f = branch(next(iter(history_set)))
        for value in (0, 1):
            for mask in range(1 << 5):
                if (not mask and value) or mask.bit_count() > isqrt(leaves):
                    continue
                child = [x for x in face if all(x[j] == value for j in range(5)
                                                if mask >> j & 1)]
                if child and len({f(x) for x in child}) == 1:
                    paths += visit(child, i+1, spent+mask.bit_count())
        assert paths
        return paths

    print("Reached histories, forcing paths, path budget, sum of separate maxima:",
          len({observed(x)[:i] for x in words for i in range(3)}),
          visit(words, 0, 0), cap, sum(map(max, zip(*prices.values()))))


if __name__ == "__main__":
    stress_boundary()
    history()
