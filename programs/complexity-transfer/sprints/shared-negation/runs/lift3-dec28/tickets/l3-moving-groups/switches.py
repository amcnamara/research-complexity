"""The same global answer can coexist with alternating corrections."""
from itertools import combinations, permutations, product


def chain():
    n = 0
    for length in range(1, 10):
        # Select the exposed partial of each slot. The other one is zero.
        for x in product((0, 1), repeat=length):
            for t in range(length+1):
                partial = [int(i < t) for i in range(length)]
                u = [0]*(2*length+2)
                for i, a in enumerate(x):
                    u[2*i+a] = partial[i]
                u[-2] = 1
                assert all(not (i and j) for i, j in zip(u[::2], u[1::2]))
                assert sum(u[2*i+a]*u[-2] for i, a in enumerate(x)) % 2 == t % 2
                n += 1
    print("fixed-sign correction states", n)


def rectangles():
    # A repeated record at the diagonal locations forces both crosses.
    # Enumerate all increasing outputs on a grid of two ordered local views.
    n = 0
    for length in range(2, 8):
        for bars in combinations(range(2*length), length):
            # Lower thresholds decrease as the first input increases.
            levels = [length - (k-j) for j, k in enumerate(bars)]
            f = lambda a, b: int(b >= levels[a])
            path = [f(i, length-1-i) for i in range(length)]
            for a, b in combinations(range(length), 2):
                if f(a, length-1-b) == f(b, length-1-a):
                    assert len(set(path[a:b+1])) == 1
                n += 1
    print("monotone crossed intervals", n)


def records():
    n = 0
    # Arbitrary record order. A record need not be an interval.
    for length in range(2, 8):
        for key in product(range(3), repeat=length):
            for y in product((0, 1), repeat=length):
                if any((key[i], y[i]) == (key[j], y[j]) and
                       len(set(y[i:j+1])) > 1 for i, j in combinations(range(length), 2)):
                    continue
                cuts = [i for i in range(length-1) if y[i] != y[i+1]]
                assert len({(key[i], y[i]) for i in cuts}) == len(cuts)
                assert len(cuts) <= 2*len(set(key))
                n += 1
    print("permitted records and outputs", n)


def omitted_placements():
    n = 0
    # Find a common direction on half the slots even when eligible sets move.
    slots = [set(s) for s in combinations(range(6), 3)]
    for first in slots:
        for order in permutations(range(6)):
            a = [set(order[i:i+3]) for i in range(4)]
            directions = [len(z & first) >= 2 for z in a]
            assert max(directions.count(True), directions.count(False)) >= 2
            n += 1
    print("placement majorities", n)


if __name__ == "__main__":
    chain()
    rectangles()
    records()
    omitted_placements()
