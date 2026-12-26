"""Small exact support tests for the coding corollary in robust.md."""
from fractions import Fraction as F
from itertools import product
from math import prod


def shift(word):
    return word[1:] + word[:1]


def choose(supports):
    q = len(supports)
    forward = [i for i in range(q) if supports[i] - supports[(i+1) % q]]
    back = [i for i in range(q) if supports[i] - supports[i-1]]
    i, j = next(((a, b) for a in forward for b in back if a != b),
                (forward[0], back[0]))
    choices = list(supports)
    choices[i] = choices[i] - supports[(i+1) % q]
    choices[j] = choices[j] - supports[j-1]
    return tuple(min(A) for A in choices)


def run():
    subsets = [set(j for j in range(3) if mask & (1 << j)) for mask in range(1, 8)]
    count = 0
    for q in range(2, 6):
        for supports in product(subsets, repeat=q):
            if all(t == supports[0] for t in supports):
                continue
            # Nonuniform rows, including cases with equal supports.
            rows = tuple({j: F(i+j+1, sum(i+k+1 for k in S)) for j in S}
                         for i, S in enumerate(supports))
            y = choose(supports)
            p, off, rev, r = [prod(A.get(j, 0) for A, j in zip(w, z))
                              for w in (rows, shift(rows)) for z in (y, shift(y))]
            assert p == r > 0 and off == rev == 0
            count += 1
    print("fixed cyclic pairs with unequal supports", count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    run()
