"""Finite checks of the tree amplification argument. Run with Python 3.13 and NumPy."""
from itertools import combinations, product
from math import prod

import numpy as np


def trees(labels):
    """All rooted binary trees with this leaf set, modulo child swaps."""
    if len(labels) == 1:
        yield labels[0]
        return
    for size in range(len(labels) - 1):
        for rest in combinations(labels[1:], size):
            left = (labels[0], *rest)
            right = tuple(i for i in labels if i not in left)
            for ltree in trees(left):
                for rtree in trees(right):
                    yield ltree, rtree


def paths(tree):
    if isinstance(tree, int):
        return {tree: ""}
    return {i: str(b) + path for b in range(2) for i, path in paths(tree[b]).items()}


def hull(points):
    top = min(points)
    while not all(p.startswith(top) for p in points):
        top = top[:-1]
    return {p[:j] for p in points for j in range(len(top), len(p) + 1)}


def decompose(leaf, groups):
    hs = [hull([leaf[i] for i in group]) for group in groups]
    tops = [min(h, key=len) for h in hs]
    selected = []
    live = set(range(len(groups)))
    while live:
        a = max(live, key=lambda i: len(tops[i]))
        gone = {b for b in live if not hs[a].isdisjoint(hs[b])}
        assert all(tops[a] in hs[b] for b in gone)
        live -= gone
        selected.append(a)
    # Each later selected hull lies outside the descendant cone of the current top.
    for j, a in enumerate(selected):
        for b in selected[j + 1:]:
            assert hs[a].isdisjoint(hs[b])
            assert all(not leaf[i].startswith(tops[a]) for i in groups[b])

    cuts = {tops[a] + bit for a in selected for bit in "01"}
    segments = sorted(cuts | {""}, key=len)
    component = {i: max(j for j, s in enumerate(segments) if p.startswith(s))
                 for i, p in leaf.items()}
    pairs = []
    for g in groups:
        lo, hi = min(component[i] for i in g), max(component[i] for i in g)
        assert lo < hi
        pairs.append((lo, hi))
    # Deterministic half-cut as in ForestCut.lean.
    colors = {}
    for j in range(len(segments)):
        votes = [colors[i] for i, end in pairs if end == j]
        colors[j] = 2 * sum(votes) < len(votes)
    side = {i: colors[c] for i, c in component.items()}
    assert 2 * sum(colors[i] != colors[j] for i, j in pairs) >= len(groups)
    cross = sum(len({side[i] for i in g}) == 2 for g in groups)
    assert 2 * cross >= len(groups)
    return selected, side, len(cuts), cross


def amplitude(tree, rng):
    """Scalar complex tree of edge dimension two, labelled axes."""
    def random(shape):
        return rng.normal(size=shape) + 1j * rng.normal(size=shape)

    def recurse(t):
        if isinstance(t, int):
            return random((2, 2)), [t]
        a, order_a = recurse(t[0])
        b, order_b = recurse(t[1])
        arr = np.einsum("ia,jb,abc->ijc", a.reshape(-1, 2), b.reshape(-1, 2),
                        random((2, 2, 2)))
        return arr.reshape((2,) * (len(order_a) + len(order_b) + 1)), order_a + order_b

    arr, order = recurse(tree)
    a = arr[..., 0].transpose(np.argsort(order))
    return a / np.linalg.norm(a)


def matrix(a, left):
    left = list(left)
    return a.transpose(left + [i for i in range(a.ndim) if i not in left]).reshape(
        2 ** len(left), -1)


def probabilities(groups):
    # Independent uniform copied bits, also for the three-leaf group.
    n = sum(map(len, groups))
    p = np.zeros((2,) * n)
    for x in product((0, 1), repeat=n):
        if all(len({x[i] for i in g}) == 1 for g in groups):
            p[x] = 2.0 ** -len(groups)
    return p


def numerical(tree, groups, selected, side, cuts, cross, p, rng):
    a = amplitude(tree, rng)
    left = [i for i, b in side.items() if b]
    mat = matrix(a, left)
    rank = np.linalg.matrix_rank(mat)
    assert rank <= 2 ** cuts
    op = np.linalg.norm(matrix(np.sqrt(p), left), 2)
    assert abs(op ** 2 - 2.0 ** -cross) < 1e-12
    aff = np.sum(np.sqrt(p) * abs(a))
    assert aff ** 2 <= rank * op ** 2 + 1e-12

    # Set all earlier and omitted sites, then trace the remaining suffix.
    for pos, j in enumerate(selected):
        current = list(groups[j])
        later = [i for k in selected[pos + 1:] for i in groups[k]]
        fixed = sorted(set(range(a.ndim)) - set(current + later))
        raw = a.transpose(fixed + current + later)
        for block in raw.reshape(2 ** len(fixed), 2 ** len(current), -1):
            u, s, _ = np.linalg.svd(block, full_matrices=False)
            assert np.linalg.norm(s[2:]) < 1e-12
            original = (abs(block) ** 2).sum(axis=1)
            reduced = (abs(u[:, :2] * s[:2]) ** 2).sum(axis=1)
            assert np.allclose(original, reduced, atol=1e-12, rtol=1e-12)


def controls():
    # Candidate can suppress one control cell or reweight both.
    for i, j in product(range(11), repeat=2):
        p = np.array([0.25, 0.75])
        q = np.array([i / 10, 1 - i / 10])
        score = np.array([j / 10, 1.0])
        assert (np.sqrt(p * q) @ score) ** 2 <= p @ (score ** 2) + 1e-14
    # Full-rank outgoing Gram. A scalar row cannot implement this form.
    b = np.array([[1, 0, 1j], [0, 1j, 0]])
    assert np.linalg.matrix_rank(b @ b.conj().T) == 2
    print("121 control reweightings and a rank-two suffix")


if __name__ == "__main__":
    rng = np.random.default_rng(924035)
    for n, expected in [(6, 945), (7, 10395)]:
        groups = [(0, 1), (2, 3), tuple(range(4, n))]
        p = probabilities(groups)
        checks = 0
        sizes = set()
        for t, tree in enumerate(trees(tuple(range(n))), 1):
            result = decompose(paths(tree), groups)
            sizes.add(len(result[0]))
            if t % 73 == 1:
                numerical(tree, groups, *result, p, rng)
                checks += 1
        assert t == expected and sizes == {1, 2, 3}
        print(n, "leaves,", t, "trees,", checks, "complex tests")
    controls()
