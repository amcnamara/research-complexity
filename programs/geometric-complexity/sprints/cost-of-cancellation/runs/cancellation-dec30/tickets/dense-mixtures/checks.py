"""Finite algebra checks for variation, direction and dense histogram lemmas."""
from itertools import combinations, permutations, product
from random import Random


def variation():
    # Compare the paired columns at all possible order tuples for t=1.
    left = range(2)
    right = range(2, 4)
    weights = [dict(zip(product(left, right), w)) for w in
               [(9, 9, 9, 9)] + [tuple(9+(i == j) for i in range(4)) for j in range(4)]]
    orders = list(permutations(range(4)))
    count = 0
    for A, B, j in product(orders, orders, right):
        old = B[:B.index(j)]
        changes = []
        for gamma in weights:
            def slack(word):
                loss = 0
                for (a, h), w in gamma.items():
                    end = a if A.index(a) > A.index(h) else h
                    loss += w*(end in word and not (a in word and h in word))
                return loss
            assert slack(old) >= 0 and slack(old+(j,)) >= 0
            defect = (1+orders.index(B))*(sum(gamma.values())+orders.index(A))
            delta = (defect+slack(old+(j,)))-(defect+slack(old))
            changes.append(delta)
            count += 1
        for v, (a, h) in enumerate(product(left, right)):
            assert changes[v+1]-changes[0] == (j == h)*(
                (A.index(a) < A.index(j)) - (B.index(a) < B.index(j)))
    print("adjacent differences", count)


def directional():
    # Rank-one factors for a single bit and two right coordinates, both
    # orientations. Tailor the directions to the bit using orthogonal vectors.
    ground = list(product(range(2), range(2)))
    good = 0
    for order in permutations(ground):
        success = [i for i in range(2) if order.index((i, i)) < order.index((1-i, i))]
        good += len(success)
        assert len(success) <= 2
    assert good == 24
    print("orders and sum of successes", 24, good)


def record(b, s, lo, size, bound):
    if size == 1:
        return abs(b-lo*s), lo
    mid = lo+2*(size-1)
    d, key = record(abs(b-mid*s), s, 2, size//2, bound)
    pos = max(0, b-mid*s)
    neg = max(0, mid*s-b)
    return d, mid+min(key, bound*pos)-min(key, bound*neg)


def atoms(b, s, q, scale):
    for lo in range(min(4, q+1)):
        n = (q-lo)//4+1
        # Integer units for amounts. This uses only small, exactly
        # representable dyadic numbers when a key falls between bins.
        d, key = record(b, s, lo, 1 << (n-1).bit_length(), 16*(q+1)/scale)
        assert 0 <= key <= 16*(q+1)
        amount = max(0, s-d)
        if amount:
            assert key == int(key) and key <= q
        yield key, amount


def histogram():
    scale = 1024
    count = 0
    rng = Random(1634)
    for q in range(1, 120):
        for s in (scale, scale+71, 3*scale):
            for k in range(q+1):
                for b in {k*s, max(0, k*s-1), min(q*s, k*s+1), rng.randrange(q*s+1)}:
                    data = list(atoms(b, s, q, scale))
                    assert sum(x for _, x in data) == s
                    assert sum(k*x for k, x in data) == b
                    assert all(sum(x for k, x in data if k >= j) ==
                               min(s, max(0, b-(j-1)*s)) for j in (1, k or 1, k+1, q))
                    count += 1
    print("histograms, dyadic arithmetic", count)


def routing():
    # Keys in eighths. Signed amounts in quarters of H. Include all
    # exchanges admitted by the inequalities, not only actual swaps.
    def tag(x):
        return max(0, 4-2*min(x % 8, -x % 8))

    def possible(x):
        return range(-tag(x), tag(x)+1)

    def close(x, y):
        return 2*max(0, 4-max(0, y-x))

    def totals(x, y, a, b):
        return [a*(abs(x-8*k) < 2)+b*(abs(y-8*k) < 2) for k in range(3)]

    count = 0
    for x, y in product(range(17), repeat=2):
        u, v = sorted([x, y])
        assert tag(u) == min(tag(x)+2*max(0, x-y), tag(y)+2*max(0, y-x))
        for a, b in product(possible(x), possible(y)):
            matched = False
            for c in possible(u):
                d = a+b-c
                if d not in possible(v):
                    continue
                if abs(c-a) > close(x, y) or abs(c-b) > close(y, x):
                    continue
                assert totals(x, y, a, b) == totals(u, v, c, d)
                matched = True
                count += 1
            assert matched
    print("allowed switch configurations", count)


def margins():
    count = 0
    caps = (2, 3)
    q = 3
    for a, b in product(product(range(3), repeat=q), product(range(4), repeat=q)):
        left = [sum(a), sum(b)]
        right = [sum(caps)-x-y for x, y in zip(a, b)]
        sorted_sum = [sum(min(s, max(0, u-j*s)) for s, u in zip(caps, left))
                      for j in range(q)]
        assert sum(sorted_sum) == sum(left)
        for k in range(q+1):
            for S in combinations(range(q), k):
                assert sum(sum(caps)-right[j] for j in S) <= sum(sorted_sum[:k])
        count += 1
    print("fractional assignments and permuted margins", count)


if __name__ == "__main__":
    variation()
    directional()
    histogram()
    routing()
    margins()
