"""Finite identities for the projected parity contact, using only paths."""
from fractions import Fraction
from itertools import product


def bits(k):
    return product((0, 1), repeat=k)


def path_edges(k):
    return tuple((i, i + 1) for i in range(k - 1))


def check_path(k):
    edges = path_edges(k)
    incident = [[i for i, e in enumerate(edges) if v in e] for v in range(k)]
    r = sum(8 ** len(row) for row in incident)
    n = 2 * r
    score = Fraction(r * r, 4 * n)
    assert score >= k > k - 1
    words = set(bits(k))
    stable = {x for x in words if all(x[i] * x[j] == 0 for i, j in edges)}
    tables = fixed = retained = 0
    for costs in product(tuple(bits(2)), repeat=len(edges)):
        # The failed vertex is zero. All odd charges occur once on a path.
        seen = set()
        for y in bits(len(edges)):
            target = tuple((int(v == 0) + sum(y[i] for i in row)) % 2
                           for v, row in enumerate(incident))
            assert sum(target) % 2 == 1 and target not in seen
            seen.add(target)
            tables += 1
            image = set()
            excluded = set()
            for residual in product(tuple(bits(2)), repeat=len(edges)):
                fixed += 1
                alpha = [(y[i] ^ (a & c) ^ (b & d), a, b)
                         for i, ((a, b), (c, d)) in enumerate(zip(residual, costs))]
                readings = []
                correct = 0
                for v, row in enumerate(incident):
                    local = [(edges[i], alpha[i], costs[i]) for i in row]
                    value = sum(t ^ (a & c) ^ (b & d)
                                for _, (t, a, b), (c, d) in local) % 2
                    correct += int(value == target[v])
                    readings.append({entry[1 + e.index(v)] for e, entry, _ in local})
                assert correct == k - 1
                if any(len(s) != 1 for s in readings):
                    continue
                retained += 1
                x = tuple(next(iter(s)) for s in readings)
                products = tuple(a * b for _, a, b in alpha)
                assert products == tuple(x[i] * x[j] for i, j in edges)
                image.add(x)
                if not any(products):
                    excluded.add(x)
            assert image == words and excluded == stable
        assert len(seen) == 2 ** (k - 1)
    return r, score, tables, fixed, retained


if __name__ == "__main__":
    for size in (2, 3, 4):
        print(size, *check_path(size))
