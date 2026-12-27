"""Arbitrary lane permutations. Replay the binary restriction and growth step."""
from itertools import product
from random import Random


def local():
    count = 0
    for tuples in product(range(2), repeat=4):
        x, y = tuples[:2], tuples[2:]
        if any(a*b for a, b in zip(x, y)):
            continue
        assert x[1]*y[0]+x[0]*y[1] <= 1
        if not (x[1]*y[0] or x[0]*y[1]):
            continue
        count += 1
        for base in range(2):
            alice = x[1-base]*y[base]
            bob = x[base]*y[1-base]
            assert alice + bob == 1
            assert bob == x[1-(1-base)]*y[1-base]
    assert count == 2


def runs(word):
    return 1+sum(x != y for x, y in zip(word, word[1:]))


def check_all(n):
    for k in range(1, n+1):
        for first in product(range(2), repeat=k):
            chains = []
            for flag in (0, 1):
                word = [x ^ side ^ (i % 2)*flag
                        for i, x in enumerate(first) for side in (0, 1)]
                chains.append(runs(word))
            assert sum(chains) == 3*k+1
    print("order patterns", 2**(n+1)-2)


def shift_chain(row, rng):
    k = len(row)
    # Rows are lists of (logical position, moving side) in physical order.
    assert runs([s for _, s in row]) == k
    targets = [p+(2*(i % 2)-p) % 4 for i, (p, _) in enumerate(row)]
    for _ in range(3):
        row = [(p+(p < t), side) for (p, side), t in zip(row, targets)]
    children = []
    for i, (p, side) in enumerate(row):
        assert p % 4 == 2*(i % 2)
        order = rng.randrange(2)
        children += [(p+order, side), (p+1-order, side)]
    options = []
    for flipped in ({1, 3}, {1, 2}):
        kept = []
        for p, side in children:
            new = side ^ int(p % 4 in flipped)
            if not kept or new != kept[-1][1]:
                kept.append((p, new))
        options.append(kept)
    assert sum(map(len, options)) == 3*k+1
    return max(options, key=len)


if __name__ == "__main__":
    local()
    check_all(15)
    random = Random(20261227)
    chain = [(0, 0)]
    sizes = [1]
    for t in range(1, 21):
        chain = shift_chain(chain, random)
        assert max(p for p, _ in chain) <= 4*t
        assert 2*len(chain) >= 3*sizes[-1]+1
        sizes.append(len(chain))
    print("alternating lane counts", sizes)
