"""Finite controls for the common-restriction proof. No graph hardness assumption."""
from itertools import product


def different_cofactors():
    # The same seed is hit on two different coordinates in different copies.
    def seed(a, b, c):
        return (a and b) or c

    inputs = tuple(product((False, True), repeat=3))
    easy = {tuple(y for _ in inputs) for y in (False, True)}
    easy.update(zip(*inputs))  # all projections, including the ignored coordinate
    for i in (0, 2):
        hard = []
        for val in (False, True):
            table = tuple(seed(*x[:i], val, *x[i + 1:]) for x in inputs)
            if table not in easy:
                hard.append((val, table))
        if i == 0:
            assert hard == [(True, tuple(b or c for _, b, c in inputs))]
        else:
            assert hard == [(False, tuple(a and b for a, b, _ in inputs))]
    for a, b, c in inputs:
        # Shannon identity for either forbidden coordinate.
        assert seed(a, b, c) == (seed(False, b, c) or (a and seed(True, b, c)))
        assert seed(a, b, c) == (seed(a, b, False) or (c and seed(a, b, True)))
    print("Different hits force OR and AND, respectively, above zero gate cost.")


def placements():
    # All counts > v may be reduced to v+1 for the pruning check.
    cases = 0
    for v in range(1, 5):
        for candidates in range(1, 7):
            for hits in product(range(v + 2), repeat=candidates):
                good = sum(h <= v for h in hits)
                assert (candidates - good) * (v + 1) <= sum(hits)
                guaranteed = candidates - (sum(hits) + v) // (v + 1)
                assert good >= guaranteed
                cases += 1
            # The worst-case discard estimate is attained at full groups.
            for lost in range(candidates + 1):
                hits = [v + 1] * lost + [0] * (candidates - lost)
                assert sum(h <= v for h in hits) == candidates - sum(hits) // (v + 1)
    print(f"{cases} truncated hit profiles verified.")


def center():
    # Test the affine endpoints of allowed source weights and intervals.
    cases = 0
    for m in range(17, 501):
        for a in {1, m // 17}:
            for pairs in {1, a}:
                for dim in {1, 3 * pairs}:
                    for fixed in {0, 3 * pairs - dim}:
                        for w in {3 * m // 2, (3 * m + 1) // 2}:
                            # Narrowest legal interval for each extreme offset.
                            for slack in {0, dim // 2, dim, w}:
                                lo = w - slack
                                hi = max(w, lo + dim)
                                anchor = min(slack, dim)
                                base = m + 3 * a + (a - pairs) + fixed
                                optional = w - anchor - base
                                assert 0 <= optional <= m - 7 * a
                                bottom = base + optional
                                assert lo <= bottom <= w <= bottom + dim <= hi
                                # All forced-zero or forced-one endpoints of
                                # every further subcube are already in range.
                                for fixed_bits in {0, dim // 2, dim}:
                                    for high in {0, fixed_bits}:
                                        assert lo <= bottom + high
                                        assert bottom + high + dim - fixed_bits <= hi
                                cases += 1
    print(f"{cases} center and subcube endpoint cases verified.")


def adverse():
    # The three fixed edges in K_{3,3} make left vertex zero a singleton.
    edges = tuple(product(range(3), repeat=2))
    star = {edge for edge in edges if edge[0] == 0}
    rest = sorted(set(edges) - star)
    assert len(star) == 3
    for bits in product((0, 1), repeat=len(rest)):
        selected = [edge for edge, on in zip(rest, bits) if on]
        assert all(i != 0 for i, _ in selected)
    # Pointwise 2/3 can fall to zero on a coin-dependent restriction.
    # Three circuits compute the last bit with disjoint two-bit error cells.
    draws = (0, 1, 2)

    def correct(draw, address, x):
        output = x ^ (address == draw)
        return output == x

    for address, x in product(range(4), range(2)):
        assert sum(correct(j, address, x) for j in draws) >= 2
        assert sum(correct(j, j, x) for j in draws) == 0
    print("All 64 completions isolate a vertex. Per-draw fixing can lose all success.")


if __name__ == "__main__":
    different_cofactors()
    placements()
    center()
    adverse()
