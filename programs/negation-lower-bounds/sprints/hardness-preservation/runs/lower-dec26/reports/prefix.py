"""Finite checks of the prefix replacement argument. No circuit search."""

from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial


def bin_code(n, q, weight):
    return weight // ((n >> q) + 1)


def transitions(n, q, fixed, increments):
    """Number of strict code increases along the indicated chain."""
    c = bin_code(n, q, fixed)
    changes = 0
    for step in increments:
        fixed += step
        nxt = bin_code(n, q, fixed)
        assert c <= nxt < 1 << q
        if c != nxt:
            # At the leading differing bit the complement falls.
            leading = 1 << ((c ^ nxt).bit_length() - 1)
            assert not c & leading and nxt & leading
            changes += 1
        c = nxt
    return changes


def check_chains():
    # Gaps between increasing weights include all ordered multiplicities.
    tests = faces = 0
    for n in range(1, 11):
        for q in range(n.bit_length() + 1):
            d = n >> q
            for b in range(n + 1):
                for path in combinations(range(n + 1), b + 1):
                    steps = [y - x for x, y in zip(path, path[1:])]
                    drops = transitions(n, q, path[0], steps)
                    assert b + 1 <= (drops + 1) * (d + 1)
                    tests += 1
            for r in range(q + 1):
                dim = n >> (q - r)
                # Every nondecreasing sequence of q-bit codes on this chain
                # gives a large enough run of identical first q-r bits.
                if n <= 5 and q <= 3:
                    for row in combinations_with_replacement(range(1 << q), n + 1):
                        assert any(row[i] >> r == row[i + dim] >> r
                                   for i in range(n + 1 - dim))
                        faces += 1
                if (n + 1) % (1 << q) == 0:
                    assert dim + 1 == (1 << r) * (d + 1)
                    assert transitions(n, q, 0, [1] * dim) == (1 << r) - 1
    return tests, faces


def check_escape():
    # Native ceil-half-clique on five or six vertices after positive wiring.
    cases = 0
    for v in (5, 6):
        edges = list(combinations(range(v), 2))
        n = len(edges)
        k = (v + 1) // 2
        cliques = [tuple(edges.index(e) for e in combinations(nodes, 2))
                   for nodes in combinations(range(v), k)]
        for q in range(2, n.bit_length()):
            for x in product((0, 1), repeat=n):
                flag = sum(x) >= 2
                y = tuple(int(bit or flag) for bit in x)
                actual = any(all(y[i] for i in c) for c in cliques)
                assert actual == flag
                full = bin_code(n, q, n)
                value = bin_code(n, q, sum(y))
                for j in range(q):
                    assert (not (value >> j) & 1) == (
                        (not flag) if (full >> j) & 1 else True)
                cases += 1
    return cases


def check_pivots():
    # Every essential variable of each monotone truth table on <=4 inputs.
    cases = 0
    for k in range(1, 5):
        for table in range(1 << (1 << k)):
            def bit(x):
                return (table >> x) & 1
            if any(bit(x) > bit(x | 1 << i)
                   for x in range(1 << k) for i in range(k)):
                continue
            for i in range(k):
                if not any(bit(x) < bit(x | 1 << i) for x in range(1 << k)):
                    continue
                hits = 0
                for order in permutations(range(k)):
                    x = sum(1 << j for j in order[:order.index(i)])
                    hits += bit(x) < bit(x | 1 << i)
                assert hits * k * comb(k - 1, (k - 1) // 2) >= factorial(k)
                cases += 1
    return cases


def check_omissions():
    cases = 0
    for q in range(1, 8):
        for omitted in range(1 << q):
            seen = ((1 << q) - 1) ^ omitted
            for a, b in combinations(range(1 << q), 2):
                if (a ^ b) & omitted == 0:
                    assert b & ~a & seen
                    cases += 1
    return cases


if __name__ == '__main__':
    print("ordered weight chains, prefix rows:", check_chains())
    print("native HC escape inputs:", check_escape())
    print("essential pivots:", check_pivots())
    print("ordered pairs agreeing on omissions:", check_omissions())
