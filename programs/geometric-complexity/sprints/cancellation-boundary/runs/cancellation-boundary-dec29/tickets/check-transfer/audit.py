"""Exhaustive perfect matchings and odd cuts in two small test graphs.

All labels and weights are integral. Distinct parallel edges have distinct
positions. The singleton and joint encodings are fixed before the scores.
"""

from itertools import combinations, product
from math import comb
from random import Random


def perfect(n, edges):
    def visit(left):
        if not left:
            yield frozenset()
            return
        i = min(left)
        for k, (u, v) in enumerate(edges):
            if i in (u, v) and u in left and v in left:
                for rest in visit(left - {u, v}):
                    yield rest | {k}

    return list(visit(set(range(n))))


def odd_cuts(n, edges):
    # Take the representative of each complementary pair missing vertex n-1.
    for mask in range(1 << (n-1)):
        if mask.bit_count() % 2:
            yield frozenset(i for i, (u, v) in enumerate(edges)
                            if ((mask >> u) ^ (mask >> v)) & 1)


def cover(points, cuts, scores):
    """Return column sets for nonoptimality and for the one-edge test."""
    opt = max(scores.values())
    winners = [p for p in points if scores[p] == opt]
    allowed = frozenset().union(*winners)
    # A pair enters the row if *some* tight cut contains both edges.
    pairs = set()
    for c in cuts:
        if all(len(p & c) == 1 for p in winners):
            pairs.update(combinations(sorted(c), 2))
    single = {p for p in points if not p <= allowed}
    marked = single | {p for p in points if any(pair in pairs
                                               for pair in combinations(sorted(p), 2))}
    assert marked == {p for p in points if scores[p] < opt}
    return marked, single


def triangles():
    edges = list(combinations(range(6), 2))
    points = perfect(6, edges)
    cuts = list(odd_cuts(6, edges))
    cross = {i for i, (u, v) in enumerate(edges) if u < 3 <= v}
    marked, single = cover(points, cuts, {p: -len(p & cross) for p in points})
    assert len(points) == 15 and not single and len(marked) == 6
    print("Two triangles in K6: six losses missed by single edges, all found by pairs")


def local():
    # Two rows, four labels (0 designates the free bit), three dummies.
    # Edge 0 is a pair, edge 1 decodes to both exits. Edges 2 and 3
    # share endpoint 4. Each remaining exit has its own label.
    layer = [(0, 1), (0, 1), (0, 4), (1, 4)] + [(0, 2)]*3 + [(1, 3)]*3
    edges = layer + [(u+5, v+5) for u, v in layer] + [(k, k+5) for k in (2, 3, 4)]
    points = perfect(10, edges)
    cuts = list(odd_cuts(10, edges))
    assert len(edges) == 23 and len(cuts) == 256
    assert all(len(p & c) % 2 for p in points for c in cuts)
    first = frozenset(range(len(layer)))
    configs = {(None, None): frozenset({0}), (0, 0): frozenset({1})}
    for i, j in product(range(4), repeat=2):
        if (i, j) != (0, 0):
            configs[i, j] = frozenset({2 if i == 0 else 3+i, 3 if j == 0 else 6+j})
    assert len(configs) == 17 == len({p & first for p in points})
    assert set(configs.values()) == {p & first for p in points}

    def lift(base):
        taken = {v for k in base for v in layer[k]}
        return base | {k+10 for k in base} | {18+i for i in (2, 3, 4) if i not in taken}

    chosen = {ij: lift(base) for ij, base in configs.items()}
    assert all(p in points for p in chosen.values()) and len(points) > len(chosen)
    rng = Random(43)
    raw = [[0]*9] + [[rng.randrange(-3, 4) for _ in range(9)] for _ in range(11)]
    signs, cases, ties = set(), 0, 0
    for c, a, b in product((-1, 0, 1), repeat=3):
        f00, f01, f10, f11 = [max(0, c+a*u+b*v) for u, v in product(range(2), repeat=2)]
        delta = f11 - f10 - f01 + f00
        signs.add((delta > 0) - (delta < 0))
        if (c, a, b) == (0, 1, -1):
            assert delta == -1 and f10 + f01 - f00 == f11 + 1
        for w in raw:
            pair, left, right = w[0], w[1:5], w[5:9]
            edge_weights = [pair, left[0]+right[0]+f11-f00,
                            left[0]+f10-f00, right[0]+f01-f00] + left[1:] + right[1:]
            scores = {p: f00 + sum(edge_weights[i] for i in p & first) for p in points}
            marked, _ = cover(points, cuts, scores)
            best = max(scores.values())
            original = {}
            loss = {(u, v, x) for u, v, x in product(range(2), repeat=3)
                    if x*(c+a*u+b*v) < max(0, c+a*u+b*v)}
            for (i, j), p in chosen.items():
                u, v = int(i == 0), int(j == 0)
                g = c + a*u + b*v
                for x in range(2):
                    val = (pair if i is None else left[i]+right[j]) + x*g
                    original[i, j, x] = val
                    assert best - val == best - scores[p] + max(0, g) - x*g
                    for strict in (0, 1):
                        assert (best + strict > val) == bool(
                            strict or p in marked or (u, v, x) in loss)
            assert max(original.values()) == best
            ties += sum(v == best for v in original.values()) > 1
            cases += 1
    assert signs == {-1, 0, 1} and 0 < ties < cases
    print(f"{len(points)} perfect matchings, {len(configs)} fixed lifts, "
          f"{len(cuts)} odd cuts, {cases} scores, {ties} tied scores")


def arithmetic():
    n = 4096
    m = n * (n-3)
    s = 9*m // 2
    e = 2*(comb(s, 2) + s*m + 3*m) + s + m
    k = 1 + e + comb(e, 2) + 8*m
    allowed = [j for j in range(n+1) if 3**j <= k * 2**j]
    volume = sum(comb(n, j) for j in allowed)
    need = n - (volume.bit_length()-1)
    assert (m, max(allowed), need) == (16764928, 179, 3041)
    assert 2**(need-1) * volume < 2**n <= 2**need * volume
    print(f"n={n}, m={m}, largest trace size allowed={max(allowed)}, required thirds={need}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    local()
    triangles()
    arithmetic()
