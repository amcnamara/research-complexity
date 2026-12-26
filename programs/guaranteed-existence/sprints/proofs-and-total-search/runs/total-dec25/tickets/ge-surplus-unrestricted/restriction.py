"""Exact tests of the common planted restriction and the matching projection."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import ceil


def powerset(s):
    items = sorted(s)
    for k in range(len(items)+1):
        yield from map(frozenset, combinations(items, k))


def matching(edges):
    return all(len({x[j] for x in edges}) == len(edges) for j in (0, 1))


@cache
def rank(edges):
    return max(len(s) for s in powerset(edges) if matching(s))


def placements(n, live):
    m = 2*n
    q = n//2
    pins = [(m-1-i, n-1-i) for i in range(q)]
    assert all(i < m-q and j < n-q for i, j in live)
    places = Counter()
    for ro, co in product(permutations(range(m)), permutations(range(n))):
        def move(edges):
            return frozenset((ro[i], co[j]) for i, j in edges)
        places[move(pins), move(live)] += 1
    assert all(c == next(iter(places.values())) for c in places.values())
    swaps = []
    for a, b in ((m, n), (n, m)):
        for i, j in combinations(range(a), 2):
            def exchange(edges):
                def label(v):
                    return i if v == j else j if v == i else v
                return frozenset((label(x), y) if a == m else (x, label(y))
                                 for x, y in edges)
            for s, g in places:
                pair = exchange(s), exchange(g)
                assert pair in places
                swaps.append(((s, g), pair))
    return list(places), swaps


def check(n, live, tests):
    places, swaps = placements(n, live)
    L = ceil(len(live)/(n//2))
    trials = surviving = 0
    for name, p, neg in tests:
        assert not p & neg and all((0, j) in neg for j in range(n))
        if not matching(p):
            continue
        trials += 1
        score = {}
        alive = high = 0
        for s, g in places:
            w = rank(g & (neg | p))
            score[s, g] = w-L*len(s & neg)
            if s & neg or not p <= g | s:
                continue
            alive += 1
            assert score[s, g] == w
            high += w >= n-n//2
        assert sum(score.values())*(2*n*n) <= len(places)*len(live)*len(p)
        assert all(abs(score[a]-score[b]) <= 2*(1+L) for a, b in swaps)
        if name:
            print(f"{name} survives={alive}/{len(places)} saturates={high}/{len(places)}")
        surviving += alive
    print(f"n={n} placements={len(places)} masks={trials} surviving pairs={surviving}")


def all_masks(n):
    others = list(product(range(1, 2*n), range(n)))
    empty = frozenset((0, j) for j in range(n))
    for word in product((-1, 0, 1), repeat=len(others)):
        def selected(sign):
            return frozenset(e for e, z in zip(others, word) if z == sign)
        yield "", selected(1), empty | selected(-1)


def profiles(n):
    board = frozenset(product(range(2*n), range(n)))
    blank = frozenset((0, j) for j in range(n))
    for name, condition in (
            ("bare", lambda i, j: False),
            ("full", lambda i, j: True),
            ("fixed live", lambda i, j: j < n-n//2),
            ("row hub", lambda i, j: i == 1),
            ("hole hub", lambda i, j: j == 0),
            ("thin", lambda i, j: i == j+1),
            ("medium", lambda i, j: (i+j) % 2 == 1)):
        mask = blank | frozenset((i, j) for i, j in board if condition(i, j))
        yield name, frozenset(), mask
        pos = frozenset((i, j) for i, j in mask if i == j+1)
        yield name+" mixed", pos, mask-pos


def projection(rows, holes):
    # Expand each off-source multiplier on a graph. Drop nonmatchings
    # before multiplying by the empty source. Check the whole error ideal.
    ground = frozenset(product(range(rows), range(holes)))
    source = frozenset((0, j) for j in range(holes))
    off = sorted(ground-source)
    boards = [s for s in powerset(ground) if matching(s)]
    count = 0
    for signs in product((-1, 0, 1), repeat=len(off)):
        p = frozenset(e for e, z in zip(off, signs) if z == 1)
        neg = frozenset(e for e, z in zip(off, signs) if z == -1)
        poly = Counter()
        for t in powerset(neg):
            if matching(p | t):
                for e in powerset(source):
                    poly[p | t | e] += (-1)**(len(e)+len(t))
        assert all(len(u) <= holes+rank(p | neg) for u in poly)
        recovered = {}
        for b in boards:
            val = int(p <= b and not b & (neg | source))
            assert sum(c for u, c in poly.items() if u <= b) == val
            recovered[b] = val-sum(recovered[t] for t in powerset(b) if t != b)
            assert recovered[b] == poly[b]
        count += 1
    print(f"projection {rows}x{holes} terms={count} partial matchings={len(boards)}")


if __name__ == "__main__":
    check(2, {(0, 0), (1, 0)}, all_masks(2))
    check(3, {(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)}, profiles(3))
    projection(3, 3)
    projection(4, 2)
