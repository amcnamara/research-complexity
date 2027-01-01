"""Check the two consecutive stages in flags.md by integer arithmetic."""
from itertools import combinations, permutations, product


def subtract(left, right):
    return {k: left.get(k, 0) - right.get(k, 0)
            for k in set(left) | set(right) if left.get(k, 0) != right.get(k, 0)}


def moment(word):
    return {(i, j): 1 for i in word for j in word if i <= j}


def replay(s, groups, t):
    r = 12
    m = groups * s
    assert 2 * t + 4 * m <= 2 * r
    anchor = set(range(r))
    selector = [r + 2 * a for a in range(t)]
    starts = [r + 2 * t, r + 2 * t + 2 * m]
    orders = list(product(permutations(range(s)), repeat=groups * t))
    blocks = [list(range(s * g, (g + 1) * s)) for g in range(groups)]
    vertices = list(product((0, 1), repeat=2))
    factors = 2 * groups * (s * (s - 1) // 2)

    def masks(layer, order):
        start = starts[layer]
        guard = {1} if layer == 0 else set()
        padding = guard | set(range(2, r - t - len(guard)))
        rows = []
        for g, block in enumerate(blocks):
            for i, j in permutations(block, 2):
                A = padding | {start + 2 * i, start + 2 * j + 1}
                for a, flag in enumerate(selector):
                    p = order[g * t + a]
                    A.add(flag if p[j % s] < p[i % s] else flag + 1)
                assert len(A) == r
                rows.append(A)
        assert len(rows) == factors
        return rows

    def word(layer, a, chosen):
        # s_bit=0. The t_bit at 3r is included in the moment changes.
        return ({layer, selector[a], 3 * r} |
                {starts[layer] + 2 * i + (i not in chosen) for i in range(m)})

    def loss(A, W):
        j = len(A & W)
        return (j - 1) * (j - 2) // 2

    def reading(rows, start):
        return sum(int(selector[0] in A) - int(selector[0] + 1 in A)
                   for A in rows if start in A)

    def offset(values, vertex):
        return sum(max(0, v) - v * b for v, b in zip(values, vertex))

    def winner(value):
        return int(value > 0)

    allrows = [[masks(l, p) for p in orders] for l in range(2)]
    steps = ties = losers = 0
    for layer in range(2):
        # For every first order check all choices at the next stage.
        for n, rows in enumerate(allrows[layer]):
            assert all(reading(rows, starts[j]) == 0 for j in range(2) if j != layer)
            value = reading(rows, starts[layer])
            for g, block in enumerate(blocks):
                for a in range(t):
                    key = g * t + a
                    p = orders[n][key]
                    for q in permutations(range(s)):
                        for i in block:
                            X = {k for k in block if q[k % s] < q[i % s]}
                            lo = word(layer, a, X)
                            hi = word(layer, a, X | {i})
                            assert loss(anchor, lo) == loss(anchor, hi) == 0
                            if layer:
                                for old in allrows[0]:
                                    assert all(loss(A, lo) == loss(A, hi) == 0 for A in old)
                            l0 = sum(loss(A, lo) for A in rows)
                            l1 = sum(loss(A, hi) for A in rows)
                            assert l1 - l0 == 2 * (p[i % s] - q[i % s])
                            if p == q:
                                assert l1 == l0 == 0
                            steps += 1
                            for v in vertices:
                                cost = l0 + max(0, value) - value * v[layer]
                                assert cost >= 0
                                ties += int(cost == 0)
                                losers += int(cost > 0)
                    # Check the actual pair directions after subtracting
                    # increments at two different contexts.
                    for i in block:
                        base = subtract(moment(word(layer, a, {i})), moment(word(layer, a, set())))
                        for bits in product((0, 1), repeat=s-1):
                            X = {k for k, bit in zip((k for k in block if k != i), bits) if bit}
                            changed = subtract(moment(word(layer, a, X | {i})),
                                               moment(word(layer, a, X)))
                            pair = {}
                            for k in X:
                                for x, y in product((0, 1), repeat=2):
                                    e = tuple(sorted((starts[layer] + 2*i + x,
                                                      starts[layer] + 2*k + y)))
                                    pair[e] = 1 if x == y else -1
                            assert subtract(changed, base) == pair
    flags = 0
    for R, S in product(*allrows):
        v1 = reading(R, starts[0])
        v2 = reading(S, starts[1])
        assert offset([v1, v2], (winner(v1), winner(v2))) == 0
        for v in vertices:
            # Anchor plus equally weighted stage mixtures, before normalization.
            assert offset([v1, v2], v) == offset([v1, 0], v) + offset([0, v2], v)
            if offset([v1, v2], v) == 0:
                assert offset([v1, 0], v) == 0
        flags += 1
    print("chunk", s, "flags", flags, "steps", steps, "ties", ties, "losses", losers)


if __name__ == "__main__":
    replay(2, 2, 3)
    replay(3, 1, 2)
