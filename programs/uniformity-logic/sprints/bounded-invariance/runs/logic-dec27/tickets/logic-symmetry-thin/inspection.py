"""Checks of tuple-rank matching, clock boundaries and signed start counts."""
from bisect import bisect_left, bisect_right
from itertools import combinations, permutations, product
from math import comb, perm

from powers import passes


def enough(order, side, a, d):
    left = list(product(order, repeat=a))
    right = list(product(side, repeat=d))
    if not right:
        return False
    step_left = dict(zip(left, left[1:]))
    step_right = dict(zip(right, right[1:]))
    reached = set()
    frontier = {(left[0], right[0])}
    while frontier:
        reached.update(frontier)
        frontier = {(step_left[x], step_right[y]) for x, y in frontier
                    if x in step_left and y in step_right} - reached
    return any(x == left[-1] for x, _ in reached)


def ranks():
    tests = 0
    for d in range(2, 6):
        for a in range(1, d):
            for n in range(1, 8):
                points = tuple(range(n))
                if d == 2 and n <= 6:
                    orders = list(permutations(points))
                else:
                    orders = [points[j:]+points[:j] for j in points]
                for mask in range(1 << n):
                    yes = {v for v in points if mask >> v & 1}
                    expect = passes(n, len(yes), a, d)
                    answers = set()
                    for order in orders:
                        good = [v for v in order if v in yes]
                        bad = [v for v in order if v not in yes]
                        hit = enough(order, good, a, d) and enough(order, bad, a, d)
                        assert hit == expect
                        answers.add(hit and order[0] in yes)
                        tests += 1
                    assert (len(answers) == 2) == expect
    print("rank and order checks", tests)


def query(j, power, m, d):
    time = 2*j+3+(j+2)**power
    return (m+2*(time+1)*(2*time+1))**d


def horizons():
    tests = 0
    for power, m, d in product((1, 3, 8), (4, 9), range(2, 6)):
        sizes = [query(j, power, m, d) for j in range(1, 9)]
        assert all(p < q for p, q in zip(sizes, sizes[1:]))
        hs = {0, 1}
        for i, s in enumerate(sizes):
            last = sizes[i-1] if i else 0
            hs.update((last+1, (last+s)//2, s-1, s, s+1))
        for mask in range(256):
            present = {s for i, s in enumerate(sizes) if mask >> i & 1}
            for h in hs:
                upto = bisect_right(sizes, h)
                exact = bisect_left(sizes, h)
                assert any(s <= h for s in present) == bool(mask & ((1 << upto)-1))
                assert (h in present) == (exact < upto and bool(mask >> exact & 1))
                tests += 1
    print("inclusive and exact checks", tests)


def fixed():
    # Test the sentence 'the first point has a neighbor'. The negative
    # starts are isolates. For named positives exclude missing neighbors.
    tables = 0
    for n in range(1, 7):
        slots = list(combinations(range(n), 2))
        weighted = [0]*4
        for mask in range(1 << len(slots)):
            nonisolated = {v for i, pair in enumerate(slots) if mask >> i & 1 for v in pair}
            b = len(nonisolated)
            for k in range(1, 4):
                ways = perm(b, k)*perm(n-b, k)
                assert (ways > 0) == (min(b, n-b) >= k)
                weighted[k] += ways
            tables += 1
        for k in range(1, 4):
            signed = 0
            if 2*k <= n:
                signed = perm(n, 2*k)*sum(
                    (-1)**j*comb(k, j)*2**comb(n-k-j, 2) for j in range(k+1))
            assert weighted[k] == signed
    print("graphs for the fixed-start comparison", tables)


if __name__ == "__main__":
    ranks()
    horizons()
    fixed()
