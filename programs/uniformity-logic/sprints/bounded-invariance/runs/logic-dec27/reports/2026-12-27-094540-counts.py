"""Hour-four supervisor checks. Run with python3 -B and assertions enabled.

These finite tests use a simple edge-intersection sentence and arbitrary
truth sets. They do not implement the three-variable history compiler.
"""
from itertools import pairwise, permutations, product
from math import factorial, isqrt


def exchange(edges, n):
    """Identify the first three ranks using just the successor table."""
    if n < 2:
        return edges
    first, = set(range(n)) - {y for _, y in edges}
    second, = {y for x, y in edges if x == first}
    end = {first, second}
    return frozenset(
        (x, y) for x, y in product(range(n), repeat=2)
        if (x not in end and y not in end and (x, y) in edges)
        or (x == second and y == first)
        or (x == first and (second, y) in edges)
    )


def counts(n):
    orders = list(permutations(range(n)))
    paths = [frozenset(pairwise(o)) for o in orders]
    size = factorial(n)
    assert len(set(paths)) == size
    switches = [exchange(s, n) for s in paths]
    for o, switched in zip(orders, switches):
        assert switched == frozenset(pairwise(o[:2][::-1] + o[2:]))
    # The base path varies only in the outer sum. Both answers share it.
    totals = []
    for e in paths:
        yes = [not e.isdisjoint(s) for s in paths]
        falls = sum(a and e.isdisjoint(s) for a, s in zip(yes, switches))
        totals.append((sum(yes), falls))
    p, a = totals[0]
    assert len(set(totals)) == 1
    assert sum(x for x, _ in totals) == size * p
    assert sum(y for _, y in totals) == size * a
    fixed = [not paths[0].isdisjoint(s) for s in paths]
    diff = sum(x != y for x, y in product(fixed, repeat=2))
    assert diff == 2 * p * (size - p)
    print("size, true, true to false, ordered changes", n, p, a, diff)


def truth_sets(n):
    orders = list(permutations(range(n)))
    size = len(orders)
    separated = 0
    for mask in range(1 << size):
        true = {o for i, o in enumerate(orders) if (mask >> i) & 1}
        falls = sum(o[:2][::-1] + o[2:] not in true for o in true)
        diff = sum((x in true) != (y in true) for x, y in product(orders, repeat=2))
        small = (size - isqrt(size * size - 2 * diff)) // 2
        assert small == min(len(true), size - len(true))
        if falls == len(true):
            assert small == falls
            separated += 1
    return separated


def timer(b, depth):
    # Each yield represents one joint transition. All clock heads start at home.
    for _ in range(1 + b + 1 + b + 1):
        yield "setup"
    tape = "<" + "1" * b + ">"
    heads = [0] * depth

    def run(i):
        assert tape[heads[i]] == "<"
        heads[i] += 1
        yield "right"
        while tape[heads[i]] == "1":
            heads[i] += 1
            yield "mark"
            if i + 1 < depth:
                yield from run(i + 1)
        assert tape[heads[i]] == ">"
        while heads[i]:
            heads[i] -= 1
            yield "left"
        yield "home"

    yield from run(0)
    assert not any(heads)


if __name__ == "__main__":
    for n in range(1, 7):
        counts(n)
    print("exchange-separated truth sets", [truth_sets(n) for n in (2, 3)])
    for r in range(1, 5):
        prev = 0
        for b in range(2, 15):
            actual = sum(1 for _ in timer(b, r))
            assert actual == (2 * b + 3) * (1 + sum(b**j for j in range(r)))
            assert actual > prev
            prev = actual
    print("52 timer cases passed")
