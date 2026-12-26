"""Count the two exposures separately. Small parameters, no tail inference."""
from collections import Counter, defaultdict
from math import comb


def exercise(variant):
    n = 9
    all_set = (1 << n) - 1
    sets = range(1 << n)
    items = [[i for i in range(n) if mask >> i & 1] for mask in sets]

    def weight(i, j):
        if i == j:
            return 0
        if variant == "column":
            return int(j == 0)
        if variant == "matching":
            return int(i ^ j == 1)
        return (3 ** ((19 * i + 3 * j) % 15)) * ((i + 2 * j) % 5)

    score = [[sum(weight(i, j) for j in items[C]) for i in range(n)] for C in sets]
    # First color, then mark. A single qualifying companion is required
    # here. Three bad rows force a prefix of length ceil(3 / 8).
    many = witnessed = rows = 0
    hist = defaultdict(Counter)
    for U in sets:
        V = all_set ^ U
        bad = []
        for i in items[U]:
            C = U ^ (1 << i)
            if all(2 * score[C][p] < score[C][i] for p in items[V]):
                bad.append(i)
        q = len(bad)
        many += q >= 3
        rows += q
        counts = Counter()
        forced = 0
        for M in sets:
            hidden, seen = all_set ^ M, U & M
            good = [i for i in bad if hidden >> i & 1 and
                    2 * score[seen][i] >= score[U][i]]
            counts.update(good)
            # This order cannot use U off M.
            order = sorted(items[hidden], key=lambda i: -score[seen][i])
            if good:
                assert all(U >> i & 1 for i in order[:len(good)])
            if q >= 3 and len(good) * 8 >= q:
                assert order and U >> order[0] & 1
                forced += 1
            if len(order) >= 3:
                hist[M, seen][sum(V >> i & 1 for i in order[:3])] += 1
        assert all(4 * counts[i] >= len(sets) for i in bad)
        if q >= 3:
            assert 8 * forced >= len(sets)
        witnessed += forced

    # Now group by marks and only the marked colors. The number of
    # completions at each possible companion count is exactly binomial.
    triples = 0
    for (M, seen), h in hist.items():
        k = (all_set ^ M).bit_count()
        assert h == {x: comb(3, x) * (1 << (k - 3)) for x in range(4)}
        triples += sum(h.values())
    print(variant, rows, "bad rows,", many, "colorings with at least three,",
          witnessed, "large witness sets,", len(hist), "exposure classes,",
          triples, "completions with three hidden positions")


if __name__ == "__main__":
    assert __debug__
    for mode in ("column", "matching", "asymmetric"):
        exercise(mode)
