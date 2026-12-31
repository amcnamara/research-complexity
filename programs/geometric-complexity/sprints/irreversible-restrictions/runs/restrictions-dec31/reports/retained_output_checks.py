"""Finite tests for descendant closure, thresholds and raw triple readings."""
from collections import deque
from itertools import product


def upper_tree(bottom, shape):
    # The leaves of this smaller tree are the original bottom nodes.
    ready = deque(range(bottom))
    children = {}
    while len(ready) > 1:
        triple = tuple(ready.popleft() for _ in range(3))
        node = bottom + len(children)
        children[node] = triple
        if shape == "comb" or (shape == "mixed" and node % 4):
            ready.appendleft(node)
        else:
            ready.append(node)
    return children


def closure(seeds, children):
    marked = set(seeds)
    for node in reversed(children):
        if node in marked:
            marked.update(children[node])
    return marked


def check(labels, shape, factor):
    leaves = labels * (labels - 1) // 2
    r, j = (leaves - 1) // 2, leaves // 3
    assert leaves == 2 * r + 1 == 3 * j
    children = upper_tree(j, shape)
    assert len(children) == r - j
    u = (factor if factor else r) * r
    B = r // 2
    s = B * u // (u + r - B)
    h = s // 4
    assert 2 * r <= 5 * s and s < B
    uppers = list(children)[:h]
    A = closure(uppers, children)
    assert len(A) <= 4 * h <= s
    for node in range(j):
        if len(A) == s:
            break
        A.add(node)
    assert closure(A, children) == A and len(A) == s
    assert len(A.intersection(children)) == h and r - 1 not in A
    assert (u + r) * s <= B * (u + s)
    assert (u + r) * (s + 1) > B * (u + s + 1)
    bottoms = set(range(j))
    missing = bottoms - A
    q = len(missing)
    assert q == j - s + h
    one = next(iter(bottoms & A))
    cheap = 2 * len(closure(missing | {one}, children))
    dear = 2 * len(closure(missing | A, children))
    assert (cheap, dear) == (2 * (q + 1), 2 * (q + s))
    assert cheap + r // 8 <= r + B and dear >= r + B + r // 60
    w = 1 + u
    size = w + 2 * s
    budget = w + r + B
    for recovery in (0, 1, q // 2, q):
        limit = min(size, budget - 2 * recovery)
        assert size - limit == max(0, size + 2 * recovery - budget)
        assert limit + 2 * recovery <= budget
        assert limit == size or limit + 1 + 2 * recovery > budget


if __name__ == "__main__":
    for a, b, c in product(range(-2, 3), repeat=3):
        assert max(0, c + max(0, b - c) - a) == max(a, b, c) - a
    cases = list(product((27, 39, 51, 63), ("level", "comb", "mixed"), (3, 10, None)))
    for case in cases:
        check(*case)
    print(f"125 triple evaluations, {len(cases)} tree and budget cases passed")
