"""Finite checks for the rank replies on the four-edge cycle. Python 3.10+."""
from itertools import combinations, product

N = 4
X = range(1 << N)
FULL = (1 << N) - 1
WT = [x.bit_count() for x in X]
EDGES = (3, 6, 12, 9)  # incidence columns for the cyclic order 01,12,23,30


def le(x, y):
    return x & y == x


def span(cols):
    out = {0}
    for c in cols:
        out |= {v ^ c for v in out}
    return out


def dot(x, y):
    return (x & y).bit_count() % 2


def selected(cols, x):
    return [v for i, v in enumerate(cols) if x >> i & 1]


def anchored(cols, target, fixed, w, a, truth):
    """Choose linear maps killing fixed vectors. Exhaust only tiny quotient spaces."""
    vanish = fixed + selected(cols, a)
    forms = [f for f in range(2 << N) if all(not dot(f, v) for v in vanish)]
    basis = []
    for f in forms:
        if f not in span(basis):
            basis.append(f)
    if len(basis) <= w:
        maps = [tuple(basis)]
    else:
        maps = product(forms, repeat=w)
    need = {x for x in X if le(a, x) and WT[x] - WT[a] < w and not truth[x]}
    rows = []
    for d in maps:
        def image(v):
            return sum(dot(f, v) << i for i, f in enumerate(d))

        values = []
        for x in X:
            dp = [v == 0 for v in range(1 << w)]
            for i, c in enumerate(cols):
                u = image(c)
                dp = [dp[v] or bool((x >> i & 1) and dp[v ^ u]) for v in range(1 << w)]
            values.append(dp[image(target)])
        rows.append(values)
    for x in need:
        assert 2 * sum(row[x] for row in rows) <= len(rows)
    # Realize the existence proof here by choosing a row halving remaining errors.
    test = [True] * len(X)
    for _ in range(N + 1):
        row = min(rows, key=lambda r: sum(r[x] and test[x] for x in need))
        test = [test[x] and row[x] for x in X]
    assert not any(test[x] for x in need)
    assert all(not truth[x] or test[x] for x in X)
    assert all(not le(x, y) or not test[x] or test[y] for x in X for y in X)
    return test


def filters(w, truth):
    # Append a zero row to the primal and project out that unused dimension. In the dual, annihilate the graph of
    # lambda -> (V^T lambda, t^T lambda) before quotienting by active columns.
    unit = [1 << i for i in range(N)]
    h = [sum(dot(v, e) << i for i, v in enumerate(EDGES)) | (1 << N) for e in unit]
    dual = [not truth[FULL ^ x] for x in X]
    assert all(dual[x] == (1 << N in span(h + selected(unit, x))) for x in X)
    up = [anchored(EDGES, FULL, [1 << N], w, a, truth) for a in X]
    down = []
    for a in X:
        d = anchored(unit, 1 << N, h, w, FULL ^ a, dual)
        down.append([not d[FULL ^ x] for x in X])
    return up, down


def trial(w, truth):
    up, down = filters(w, truth)
    bands = [n // w for n in WT]
    states = pairs = strict = 0

    def within(a, b):
        return bands[a] == bands[b] and le(a, b)

    for k in range(4):
        for anchors in combinations(X, k):
            g = [any(within(a, x) and up[a][x] for a in anchors) for x in X]
            h = [all(not within(x, a) or down[a][x] for a in anchors) for x in X]
            for labels in product((0, 1), repeat=k):
                old = dict(zip(anchors, labels))
                if any(within(a, b) and old[a] > old[b] for a in anchors for b in anchors):
                    continue
                states += 1
                high = [any(within(a, x) and old[a] for a in anchors) for x in X]
                low = [any(within(x, a) and not old[a] for a in anchors) for x in X]
                rank = [2 * bands[x] + high[x] for x in X]
                score = [4 * bands[x] + (2 + g[x] if high[x] else h[x]) for x in X]
                for x in X:
                    assert 2 * rank[x] + truth[x] <= score[x]
                    assert score[x] <= 4 * bands[x] + 2 * (not low[x]) + truth[x]
                for z in X:
                    # One full increasing completion for the second endpoint.
                    r = [rank[x] + (not high[x] and not low[z] and within(z, x)) for x in X]
                    assert all(r[a] == 2 * bands[a] + old[a] for a in anchors)
                    assert all(r[a] <= r[a | (1 << i)] for a in X for i in range(N))
                    for x in X:
                        if le(x, z):
                            assert score[x] <= score[z]
                        if (score[x], WT[x]) <= (score[z], WT[z]):
                            assert 2 * r[x] + truth[x] <= 2 * r[z] + truth[z]
                            pairs += 1
                            strict += truth[x] and not truth[z]
    return states, pairs, strict


if __name__ == "__main__":
    # On C4 the two alternating perfect matchings are the minimal yes inputs.
    f = [le(5, x) or le(10, x) for x in X]
    assert all(f[x] == (FULL in span(selected(EDGES, x))) for x in X)
    counts = [trial(w, f) for w in range(1, N + 2)]
    print("states, mixed comparisons, strict charges", tuple(map(sum, zip(*counts))))
    # Empty history, one band. Both auxiliary raw scores are constant one.
    # If the weight comparison is omitted the apparent reversal 5 -> 0
    # contradicts the free order arrow 0 -> 5.
    assert f[5] and not f[0] and le(0, 5) and WT[0] < WT[5]
    print("weight tie-break necessary for admitting every auxiliary reversal")
