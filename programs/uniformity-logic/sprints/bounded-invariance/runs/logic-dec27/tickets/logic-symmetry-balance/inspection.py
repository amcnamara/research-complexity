"""Finite controls for the two directions of bounded inspection."""
from itertools import permutations
from math import factorial

from stars import lengths


def agree_at_end(order, true):
    """Least fixed point on pairs via synchronous restricted successor steps."""
    yes = [x for x in order if x in true]
    no = [x for x in order if x not in true]
    if not yes or not no:
        return False
    left = dict(zip(yes, yes[1:]))
    right = dict(zip(no, no[1:]))
    pairs = set()
    while True:
        nxt = {(yes[0], no[0])} | {(left[x], right[y]) for x, y in pairs
                                   if x in left and y in right}
        if nxt == pairs:
            return (yes[-1], no[-1]) in pairs
        pairs = nxt


def masks():
    tests = 0
    for n in range(1, 8):
        for mask in range(1 << n):
            true = {i for i in range(n) if mask >> i & 1}
            hits = 0
            for order in permutations(range(n)):
                same = agree_at_end(order, true)
                assert same == (2*len(true) == n)
                hits += same and order[0] in true
                tests += 1
            assert (0 < hits < factorial(n)) == (2*len(true) == n)
    print("orders and start sets", tests)


def forward():
    tests = 0
    for r in (1, 3, 10):
        s = 1+sum(lengths(2, r, False))
        for d in (1, 2, 4):
            def image(j):
                t = 2*j+3+(j+2)**d
                return s+12*(t+1)*(2*t+1)
            for subset in range(1 << 7):
                src = [j for j in range(1, 8) if subset >> (j-1) & 1]
                sizes = [image(j) for j in src]
                assert all(i % 2 == 0 for i in sizes)
                for n in range(1, 8):
                    for offset in (-1, 0, 1):
                        assert (any(j <= n - (offset < 0) for j in src)
                                == any(i <= image(n)+offset for i in sizes))
                        tests += 1
    print("forward horizons", tests)


if __name__ == "__main__":
    masks()
    forward()
