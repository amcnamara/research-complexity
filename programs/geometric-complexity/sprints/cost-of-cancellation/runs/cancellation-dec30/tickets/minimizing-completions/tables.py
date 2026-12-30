"""Finite exact checks of (7)–(13) and (20)–(22) on fractional prices.

Use units of 1/512 in the reset example. Only integer arithmetic is
needed there, even on the box boundary and at fractional payments.
"""
from fractions import Fraction as F
from itertools import combinations, product

SCALE = 512
P = 10 * SCALE
N = 3
S = 2
EDGES = tuple(product(range(N), repeat=2))
WORDS = tuple(product(range(2), repeat=3 * N))
WIN = (1,) + (0,) * (3 * N - 1)


def singles_pairs(word):
    return word + tuple(x * y for x, y in combinations(word, 2))


def totals(X, splits):
    return {
        (i, a): sum(splits[i, a, j] for j in range(N))
        for i, a in EDGES
    } | {
        (i, N + j): sum(X[a, j] - splits[i, a, j] for a in range(N))
        for i, j in EDGES
    }


def sample(offsets):
    X = dict.fromkeys(EDGES, SCALE)
    X.update({e: SCALE + v for e, v in zip(product(range(S), repeat=2),
                                           offsets, strict=True)})
    splits = {}
    for i in range(N):
        for a, j in EDGES:
            w = X[a, j]
            if i == S or min(a, j) >= S:
                t = w // 2
            elif a >= S:
                t = w
            elif j >= S:
                t = 0
            else:
                t = w * ((a + 2*j + 3*i) % 5) // 4
            splits[i, a, j] = t
    return X, splits


def loss(X, b, word):
    k = sum(word[:N])
    l = word[N:2*N]
    r = word[2*N:]
    return (P * (1-k)**2
            - sum(X[a, j] * l[a] * r[j] for a, j in EDGES)
            + sum(v * word[i] * word[N+x] for (i, x), v in b.items()))


def factor_row(X, b, splits, selectors):
    # (22) at the indicated selectors and (13) at k != 1.
    row = [P - sum(X.values()), P]
    row.extend(X.values())
    row.extend(b.values())
    for i in selectors:
        for a, j in EDGES:
            row.extend([splits[i, a, j], X[a, j] - splits[i, a, j]])
    assert min(row) >= 0
    assert len(row) == 3*N*N + 2 + 2*N*N*len(selectors)
    return row


def factor_column(word, selectors):
    y, l, r = word[:N], word[N:2*N], word[2*N:]
    k = sum(y)
    mask = int(k != 1)
    col = [mask, mask * ((k-1)**2-1)]
    col.extend(mask * (1-l[a]*r[j]) for a, j in EDGES)
    col.extend(mask * y[i] * side[x] for side in (l, r) for i, x in EDGES)
    for i in selectors:
        use = (1-mask)*y[i]
        for a, j in EDGES:
            col.extend([use*l[a]*(1-r[j]), use*(1-l[a])*r[j]])
    assert min(col) >= 0
    return col


def dot(row, col):
    return sum(a*b for a, b in zip(row, col, strict=True))


def reset_columns():
    # u has two distinct word points as its endpoints after translation.
    first = singles_pairs((0, 0, 0, 1, 0, 0, 1, 0, 0))
    second = singles_pairs((0, 0, 0, 0, 1, 0, 0, 1, 0))
    u = tuple(x-y for x, y in zip(first, second))
    columns = {}
    requests = []
    for word in WORDS:
        original = word if sum(word[:N]) == 1 and not word[S] else WIN
        extra = WIN if original == word else word
        base = factor_column(original, range(N))
        residual = factor_column(extra, [S])
        for k in range(5):
            # Store four times each translated point and each column.
            key = tuple(4*c + k*d for c, d in zip(singles_pairs(word), u))
            col = [4*x for x in base + residual] + [4-k, k]
            columns.setdefault(key, col)
            requests.append((word, k, key))
    return requests, columns


def check_reset():
    requests, cols = reset_columns()
    collisions = len(requests) - len(cols)
    assert collisions > 0
    cases = tied = losing = copied = 0
    for offsets in product((-4, 4), repeat=4):
        X, splits = sample(offsets)
        b0 = totals(X, splits)
        full = factor_row(X, b0, splits, range(N))
        direction = X[0, 0] - X[1, 1]
        for part in range(5):
            split = splits | {(S, S, S): part*SCALE//4}
            b = totals(X, split)
            row = (full + factor_row(X, b, split, [S])
                   + [max(direction, 0), max(-direction, 0)])
            costs = {word: loss(X, b, word) for word in WORDS}
            for word, k, key in requests:
                deficit = 4*max(direction, 0)-k*direction
                assert dot(row, cols[key]) == 4*costs[word]+deficit
                cases += 1
                tied += int(direction == 0)
                losing += int(deficit > 0)
            for word in WORDS:
                if not (word[S] or word[N+S] or word[2*N+S]):
                    y = word[:S]
                    l, r = word[N:N+S], word[2*N:2*N+S]
                    small = P*(1-sum(y))**2
                    for a, j in product(range(S), repeat=2):
                        small -= X[a, j]*l[a]*r[j]
                        for i in range(S):
                            t = split[i, a, j]
                            small += y[i]*(l[a]*t+r[j]*(X[a, j]-t))
                    assert costs[word] == small
                    copied += 1
    print('reset totals, tied, losing, repeated sums per grid, copied',
          cases, tied, losing, collisions, copied)


def check_elimination():
    # t is a rescaled difference of active weights, beta the spare
    # payment imbalance and gamma a second box coordinate. The free
    # equation is beta - gamma - t/2 = 0. The three vertices evaluate
    # to zero, beta-t-h and t-beta-h on a completion.
    h = F(1, 4)
    grid = range(-8, 9)
    columns = []
    for i in range(5):
        for j in range(5-i):
            for xi, extra in product((-1, 0, 1), (0, 1)):
                a, c = F(i, 4), F(j, 4)
                slope = a - c
                # C^T p = (slope + xi, -xi)
                p = tuple(max(0, v) + extra for v in
                          (slope+xi, -slope-xi, -xi, xi))
                columns.append((a, c, xi, p))
    trials = losing = dual_ties = multiple = 0
    for it in grid:
        t = F(it, 4)
        opts = []
        target = max(0, abs(t)-1-h)
        for ib in range(-4, 5):
            beta = F(ib, 4)
            gamma = beta-t/2
            if abs(gamma) > 1:
                continue
            support = max(0, beta-t-h, t-beta-h)
            assert support >= target
            if support == target:
                opts.append((beta, gamma))
        assert opts
        multiple += int(len(opts) > 1)
        winners = []
        for beta, gamma in opts:
            Srow = [1+beta, 1-beta, 1+gamma, 1-gamma]
            maxima = []
            for index, (a, c, xi, p) in enumerate(columns):
                vz = (a-c)*(beta-t)-h*(a+c)
                wz = -(a-c)*t-h*(a+c)-sum(p)-t*xi/2
                pay = dot(Srow, p)
                assert pay == vz - wz and pay >= 0
                assert wz <= target and vz <= target
                # Add a nonzero embedded loss as well as a slack correction.
                face = [target, target-beta+t+h, target+beta-t+h]
                assert min(face) >= 0
                corr = [1, 0, 0, 1]
                assert dot(Srow, corr) == 2+t/2
                row = [F(3, 5)] + face + Srow
                col = [1, 1-a-c, a, c] + [u+v for u, v in zip(p, corr)]
                assert dot(row, col) == F(3, 5)+dot(Srow, corr)+target-wz
                if wz == target:
                    maxima.append(index)
                    assert vz == target and pay == 0
                trials += 1
                losing += int(wz < target)
            assert maxima
            winners.append(maxima)
        assert all(w == winners[0] for w in winners)
        dual_ties += int(len(winners[0]) > 1)
    assert multiple and losing and dual_ties
    print('dual pairings, losing, prices with multiple primal / dual choices',
          trials, losing, multiple, dual_ties)


if __name__ == '__main__':
    check_reset()
    check_elimination()
