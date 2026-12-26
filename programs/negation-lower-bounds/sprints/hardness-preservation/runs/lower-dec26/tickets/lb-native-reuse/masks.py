"""Exact truth-table tests for (5), (6), (10), (16) and the cuts of (17)."""

from functools import cache
from itertools import product
from math import prod

M = 4
I = tuple(range(M))
WORDS = range(1 << M)
FUNCTIONS = [
    f for f in range(1 << len(WORDS))
    if all(not (f >> x & 1) or all(f >> (x | (1 << i)) & 1 for i in I)
           for x in WORDS)
]
assert len(FUNCTIONS) == 168
# One bit per (increasing function, input). The ordinary circuit is a
# signed table DNF with a hardwired truth table for each function.
FULL = (1 << (len(WORDS) * len(FUNCTIONS))) - 1
X = [sum(((x >> i) & 1) << (j * len(WORDS) + x)
         for j in range(len(FUNCTIONS)) for x in WORDS) for i in I]
LABEL = [sum(((f >> y) & 1) * ((1 << len(WORDS)) - 1) << (j * len(WORDS))
             for j, f in enumerate(FUNCTIONS)) for y in WORDS]


def join(values):
    out = 0
    for v in values:
        out |= v
    return out


def meet(values):
    out = FULL
    for v in values:
        out &= v
    return out


@cache
def table(pos, neg):
    return join(LABEL[y] & meet(pos[i] if y >> i & 1 else neg[i] for i in I)
                for y in WORDS)


TRUE = table(tuple(X), tuple(FULL ^ x for x in X))
assert TRUE == sum(f << (j * len(WORDS)) for j, f in enumerate(FUNCTIONS))
FALSE = FULL ^ TRUE
# The one-bit failing reference, together with the formerly proposed rule.
assert (lambda x: x & 1)(0) == 0 and (lambda x: x & 1)(1) != 0


@cache
def threshold(weights, a):
    row = [FULL] + [0] * a
    for i, w in enumerate(weights):
        row = [v | (X[i] & row[max(0, j - w)]) for j, v in enumerate(row)]
    return row[a]


def choices(indices, t):
    if not t:
        return [dict.fromkeys(indices, 0)]
    if t >= len(indices):
        return [dict(zip(indices, range(len(indices))))]
    return [dict(zip(indices, colors))
            for colors in product(range(2 * t), repeat=len(indices))]


def evaluate(high, low, w, a, t, d):
    def fixed(h, l):
        @cache
        def state(A, B, C):
            used = sum(w[i] for i in C)
            pos, neg = list(X), [None] * M
            for i in I:
                if i in h and h[i] in A:
                    pos[i], neg[i] = FULL, 0
                elif (i in l and l[i] in B) or i in C:
                    pos[i], neg[i] = 0, FULL
                elif i in h:
                    others = meet(X[j] for j in h if j != i and h[i] == h[j])
                    neg[i] = (others & state(A | {h[i]}, B, C)) if t else 0
                elif i in l:
                    others = join(X[j] for j in l if j != i and l[i] == l[j])
                    neg[i] = (others | state(A, B | {l[i]}, C)) if t else FULL
                elif used + w[i] <= d:
                    neg[i] = state(A, B, C | {i})
                else:
                    remain = tuple(w[j] if j != i and j not in C else 0 for j in I)
                    neg[i] = threshold(remain, a)
            return table(tuple(pos), tuple(neg))

        out = state(frozenset(), frozenset(), frozenset())
        state.cache_clear()
        return out

    return join(meet(fixed(h, l) for l in choices(low, t)) for h in choices(high, t))


def test():
    cases = cuts = 0
    for parts in product(range(3), repeat=M):
        h, l, pool = [tuple(i for i in I if parts[i] == j) for j in range(3)]
        for weights in product((1, 2, 3), repeat=len(pool)):
            w = tuple(dict(zip(pool, weights)).get(i, 0) for i in I)
            for t in ([0, 1, 2] if h or l else [0]):
                yes = TRUE & threshold(tuple(int(i in h) for i in I), max(0, len(h)-t))
                no = FALSE & ~threshold(tuple(int(i in l) for i in I), t+1)
                if t == 0 and not pool:
                    ref = LABEL[sum(1 << i for i in h)]
                    out = (ref & meet(X[i] for i in h)) | (~ref & join(X[i] for i in l))
                    assert not ((yes & ~out) | (no & out))
                for d in range(sum(w) + 2):
                    count = sum(sum(w[i] for i in pool if x >> i & 1) <= d
                                for x in WORDS if all(not (x >> i & 1) for i in h+l))
                    assert count * (1 << sum(w)) <= (1 << d) * prod((1 << v)+1 for v in weights)
                    answers = []
                    for a in range(sum(w) + 1):
                        out = evaluate(h, l, w, a, t, d)
                        assert not (yes & threshold(w, a) & ~out)
                        assert not (no & ~threshold(w, a+d+1) & out)
                        answers.append(out)
                        cases += 1
                    for z in range(1, sum(w) + d + 2):
                        a = max(0, z - d - 1)
                        guard = threshold(w, a)
                        cut = threshold(w, z) | (guard & answers[a])
                        assert not (yes & (cut ^ guard))
                        assert not (no & (cut ^ threshold(w, z)))
                        cuts += 1
    print(f'{len(FUNCTIONS)} functions x {len(WORDS)} inputs, {cases} tests, {cuts} shifted cuts')


if __name__ == '__main__':
    test()
