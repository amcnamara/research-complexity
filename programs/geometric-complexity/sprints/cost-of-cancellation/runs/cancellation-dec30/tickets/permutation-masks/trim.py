"""Exact four-label checks of the counting argument in trim.md.
Synthetic active lists test the linear statement, without claiming a circuit.
"""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial
from sections import B, eliminate, rank, rectangle

Q = 2
L = 2
I = range(B)
J = range(Q)
N = B*B


def errors(row, pi, labels):
    return tuple(v for j in J for v in rectangle(row[j*N:(j+1)*N])) + tuple(
        row[j*N+i*B+pi[i]] for i in labels for j in J)


def payload(a, k, pi):
    return tuple(int(j == k)*(int(pi[i] == a)-int(x == a))
                 for j, i, x in product(J, I, I))


def lists(pi):
    # Two popular independent errors and one rare error. A second case
    # embeds the rare error in just one of the six independent payloads.
    rect = tuple(int((j, i, a) == (0, 1, 1)) for j, i, a in product(J, I, I))
    match = tuple(int((j, i) == (1, 0)) for j, i, a in product(J, I, I))
    rare = tuple(int((j, i) == (1, 1)) for j, i, a in product(J, I, I))
    good = [payload(a, k, pi) for a, k in product(range(1, B), J)]

    def plus(x, y):
        return tuple(a+b for a, b in zip(x, y, strict=True))

    rows = [plus(x, (rect, match)[i % 2]) for i, x in enumerate(good)]
    first = rows + [rect, match, rare]
    yield first, 1
    # Retain the rare rank upon loss of one payload by tying the cost.
    yield [plus(good[0], rare), rare] + rows[1:] + [rect, match], 2
    # Without this additional row the rare direction could be deleted.
    yield [plus(good[0], rare), rare, rare] + rows[1:] + [rect, match], 0


def subsets(xs):
    return (s for n in range(len(xs)+1) for s in combinations(xs, n))


def check(pi, rows, lost):
    labels = tuple(range(len(rows)))
    assert rank(rows) == (B-1)*Q+3
    image = [errors(row, pi, I) for row in rows]

    @lru_cache(None)
    def cost_rank(values):
        return rank(values)

    def r(ids):
        return cost_rank(tuple(sorted({image[i] for i in ids})))

    def cost(ids):
        return len(rows)-len(ids)+L*r(ids)

    # Break cost ties towards deletion.
    kept = min(subsets(labels), key=lambda ids: (cost(ids), len(ids)))
    e = r(kept)
    assert len(labels)-len(kept) == lost and cost(kept) <= L*r(labels)
    for u in subsets(kept):
        assert len(kept)-len(u) >= L*(e-r(u))

    pivots = [p for p in permutations(kept, e) if r(p) == e]
    assert len(pivots) >= L**e*factorial(e)
    retained = [rows[h] for h in kept]
    matched_rows = next(u for u in subsets(I)
                        if rank([errors(row, pi, u) for row in retained]) == e)
    assert len(matched_rows) <= 2
    short = lambda v: errors(v, pi, matched_rows)
    # Test every ordered pivot basis on the shorter restriction.
    for p in pivots:
        assert rank([short(rows[h]) for h in p]) == e

    # One representative pivot basis for the second stage.
    order = list(pivots[0])+list(kept)
    p, _, repaired = eliminate([rows[i] for i in order], short)
    assert p == list(range(e))
    repaired = repaired[e:]
    assert not any(any(errors(row, pi, I)) for row in repaired)
    s = B-1-(lost+Q-1)//Q
    assert rank(repaired) >= s*Q
    units = []
    for row in repaired:
        xy = []
        for j in J:
            x = tuple(row[j*N]-row[j*N+a] for a in I)
            y = tuple(row[j*N+i*B] for i in I)
            assert y == tuple(x[a] for a in pi)
            xy.append((x, y))
        units.append(xy)

    @lru_cache(None)
    def dimension(cols):
        return rank(cols)

    def walk(cols, possible):
        if len(cols) == s:
            assert pi in possible and len(possible) <= factorial(B-s)
            return 1, len(possible)
        choices = leaves = largest = 0
        for slot in units:
            for x, y in slot:
                if dimension(cols+(x,)) > len(cols):
                    after = [p for p in possible if tuple(x[a] for a in p) == y]
                    n, z = walk(cols+(x,), after)
                    choices += 1
                    leaves += n
                    largest = max(largest, z)
                    break
        assert choices >= Q*(s-len(cols))
        return leaves, largest

    leaves, largest = walk((), list(permutations(I)))
    assert leaves >= Q**s*factorial(s)
    return lost, e, len(pivots), s, leaves, largest


def main():
    stats = [check(pi, rows, lost) for pi in permutations(I) for rows, lost in lists(pi)]
    print("cases", len(stats), "distinct (deleted, error rank, pivot orders, columns, messages, completions)")
    for line in sorted(set(stats)):
        print(line)


if __name__ == "__main__":
    main()
