"""Finite checks of the direct labelled version and the exact timer."""

from itertools import permutations, product
from math import comb, factorial


def paired(word, order, *, monotone=True):
    if word[order[0]][0] != 0 or word[order[-1]][0] != 1:
        return False
    for a, b in zip(order, order[1:]):
        if word[a][0] == word[b][0]:
            return False
        if word[a][0] == 0 and word[a][1] != word[b][1]:
            return False
    return (not monotone or
            all(i < j or word[i][0] != word[j][0]
                for k, i in enumerate(order) for j in order[k+1:]))


def check_merge():
    letters = tuple(product(range(2), repeat=2))
    for m in range(1, 7):
        orders = list(permutations(range(m)))
        hits = 0
        for word in product(letters, repeat=m):
            parts = [[i for i, a in enumerate(word) if a[0] == s] for s in (0, 1)]
            left, right = ([word[i][1] for i in group] for group in parts)
            good = [order for order in orders if paired(word, order)]
            expected = [tuple(i for p in zip(*parts) for i in p)] if left == right else []
            assert good == expected
            hits += len(good)
        assert hits == (0 if m % 2 else comb(m, m//2) * 2**(m//2))
        print("events", m, "word/order tests", 4**m * len(orders), "pass", hits)

    # Four physical points with two repeated equal cells on each side.
    repeat = [(0, 0), (0, 0), (1, 0), (1, 0)]
    assert sum(paired(repeat, p, monotone=False) for p in permutations(range(4))) == 4
    assert sum(paired(repeat, p) for p in permutations(range(4))) == 1
    unequal = [(0, 0), (0, 1), (1, 1), (1, 0)]
    assert any(paired(unequal, p, monotone=False) for p in permutations(range(4)))
    assert not any(paired(unequal, p) for p in permutations(range(4)))


def timer(j, depth):
    tick = 1   # left delimiter
    point = 1
    for _ in range(j):
        tick += 1
        point += 1
    tick += 1  # right delimiter
    point -= 1
    while point:
        tick += 1
        point -= 1
    tick += 1  # stay at left
    heads = [point] * depth
    direction = [1] * depth
    while True:
        tick += 1
        for i, d in enumerate(direction):
            if 0 <= heads[i]+d <= j+1:
                heads[i] += d
                break
            direction[i] *= -1
        else:
            return tick


def check_clocks():
    tested = 0
    for d in range(1, 5):
        prev = 0
        for j in range(1, 13):
            t = timer(j, d)
            assert t == 2*j+3+(j+2)**d and t > prev
            prev = t
            tested += 1
    print("timers", tested)
    # Only arithmetic here. Toggle zero and a repeated indexed history.
    checks = 0
    for k in (1, 10, 13):
        for t in range(4):
            n = 4*k*(t+1)*(2*t+1)
            universe = (2**n-2) << (n*(n-1))
            for paths in (0, 1, 2):
                delta = factorial(n) * paths
                assert delta <= universe
                support = universe - delta
                assert divmod(universe-support, factorial(n)) == (paths, 0)
                assert support.bit_length() <= n*n
                checks += 1
    print("arithmetic cases", checks)


if __name__ == "__main__":
    check_merge()
    check_clocks()
