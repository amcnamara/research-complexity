"""Reverse rank comparison and the inclusive clock with exact image tests."""
from bisect import bisect_left, bisect_right
from itertools import permutations, product

from arithmetic import length


def compare(order, yes):
    if len(order) < 2:
        return False
    # The two names for tags are interpreted in the order under test.
    left = list(product(order, repeat=2))
    right = [(i, j, a, b, c) for i in order if i in yes for j in order if j not in yes
             for a, b, c in product(order[:2], repeat=3)]
    if not right:
        return False
    jump = [dict(zip(seq, seq[1:])) for seq in (left, right)]
    step = {(left[0], right[0])}
    reached = set()
    while step:
        reached |= step
        step = {(jump[0][x], jump[1][y]) for x, y in step
                if x in jump[0] and y in jump[1]} - reached
    return any(x == left[-1] for x, _ in reached)


def reverse():
    tests = 0
    for n in range(1, 10):
        points = tuple(range(n))
        orders = (list(permutations(points)) if n <= 6 else
                  [points[j:]+points[:j] for j in points])
        for mask in range(1 << n):
            yes = {i for i in points if mask >> i & 1}
            expect = 8*len(yes)*(n-len(yes)) >= n*n
            answers = set()
            for order in orders:
                passed = compare(order, yes)
                assert passed == expect
                answers.add(passed and order[0] in yes)
                tests += 1
            assert (len(answers) == 2) == expect
    print("rank comparisons", tests)


def image(j, exponent, shift):
    t = 2*j + 3 + (j+2)**exponent
    return length(shift+2*(t+1)*(2*t+1))


def forward():
    tests = 0
    for exp, shift in product((1, 2, 5), (2, 4, 17)):
        images = [image(j, exp, shift) for j in range(1, 9)]
        for k, n in enumerate(images):
            last = images[k-1] if k else 0
            assert last+1 < n and n % 4 == 3
            for h in (last+1, (last+n)//2, n-1, n, n+1):
                through = bisect_right(images, h)
                exact = bisect_left(images, h)
                assert through == k+(n <= h)
                for mask in range(256):
                    witness = [size for i, size in enumerate(images) if mask >> i & 1]
                    assert any(s <= h for s in witness) == bool(mask & ((1 << through)-1))
                    assert (h in witness) == (exact < through and bool(mask >> exact & 1))
                    tests += 1
    print("exact and inclusive comparisons", tests)


if __name__ == "__main__":
    reverse()
    forward()
