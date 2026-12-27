"""Check the change of maximum on complete prefixes with arbitrary marks.

The foreign arcs here are from two concrete paths on at most four points.
We make no balance test on their marks. This is the intermediate stage,
where partial records can still have odd numbers of marked endpoints.
"""

from collections import Counter
from itertools import permutations, product
from math import factorial


def fixed_comparison():
    # Threshold "there is an earlier vertex" and the same last label 2.
    def word(order):
        return tuple(int(order.index(x) > 0) for x in range(3))

    fixed = Counter([word((0, 1, 2))])
    together = Counter(word(p) for p in permutations(range(3)) if p[-1] == 2)
    assert fixed[(0, 1, 1)] == 1 and fixed[(1, 0, 1)] == 0
    assert together[(0, 1, 1)] == together[(1, 0, 1)] == 1

    # One marked edge 0 -> 1, new point 2. The old flag is at label 0
    # or 1. Use just the port records, ordered tail before head here.
    # Incoming tokens sort after outgoing tokens of the same vertex.
    def sign(arcs):
        w = [(v, role) for a, b in arcs for role, v in enumerate((a, b))]
        inv = sum(t > u for j, t in enumerate(w) for u in w[j+1:])
        return (-1)**(inv + len(arcs))

    old_last, old_first = sign([(0, 1)]), sign([(1, 0)])
    assert old_last - old_first == 2*old_last == -2
    assert old_last + old_first == 0


def decorations(n):
    for path in permutations(range(n)):
        for marks in product((1, 2), repeat=n-1):
            yield tuple(zip(path, path[1:], marks))


def coefficient(order, arcs, cap):
    n = len(order)
    rank = [order.index(v) for v in range(n)]
    tokens = []
    ports = [[0]*4 for _ in order]
    near, far = [0]*n, [0]*n
    for i, path in enumerate(arcs):
        for x, y, mark in path:
            ports[x][2*i] = ports[y][2*i+1] = mark
            if mark == 2:
                tokens.extend(((x, 2*i), (y, 2*i+1)))
            if rank[x]+1 == rank[y]:
                near[x] |= 1 << i
            if rank[x] > rank[y]+1:
                far[x] |= 1 << i
    inv = sum(t > u for j, t in enumerate(tokens) for u in tokens[j+1:])
    w = tuple((tuple(ports[x]), min(cap, rank[x]), near[x], far[x]) for x in range(n))
    return w, (-1)**(inv + len(tokens)//2)


def check(n, cap=1):
    assert n in (2, 3, 4)
    m = n-1
    actual, tagged = Counter(), Counter()
    count = 0
    for old in permutations(range(m)):
        for arcs in product(decorations(n), repeat=2):
            word, sign = coefficient(old + (m,), arcs, cap)
            if tuple(sorted(word[:-1])) == word[:-1]:
                # Canonical after clearing the old flag.
                actual[word] += sign
            if old[-1] == m-1 and tuple(sorted(word[:-2])) == word[:-2]:
                # Canonical with the old flag last among the old labels.
                tagged[word] += sign
            count += 1
    assert count == factorial(m)*(factorial(n)*2**(n-1))**2

    possible = set(actual)
    possible.update(tuple(sorted(w[:-1])) + w[-1:] for w in tagged)
    wrong = missed = 0
    for w in possible:
        d = [rec[0].count(2) for rec in w[:-1]]
        exact = unsigned_move = distinct = 0
        for h in range(m):
            key = w[:h] + w[h+1:-1] + (w[h], w[-1])
            signed = (-1)**(d[h]*sum(d[h+1:])) * tagged[key]
            exact += signed
            unsigned_move += tagged[key]
            if h == 0 or w[h-1] != w[h]:
                distinct += signed
        assert exact == actual[w]
        wrong += unsigned_move != exact
        missed += distinct != exact
    if n == 4:
        assert wrong > 0
        # At cap two the old maximum is already unique by rank here.
        assert (missed > 0) == (cap == 1)
    print("size, cap, histories, canonical words, errors without sign / skipping copies",
          n, cap, count, len(possible), wrong, missed)


if __name__ == "__main__":
    fixed_comparison()
    for size in (2, 3, 4):
        check(size)
    check(4, cap=2)
