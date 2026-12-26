"""Exact hidden-choice bounds and genuine upper-layer partners."""
from collections import Counter
from itertools import product, combinations
from math import comb, ceil, exp, prod

checks = Counter()


def hidden(a, J):
    return sum(i in J and j in J for i, j in zip(a[::2], a[1::2]))


for b in range(1, 5):
    blocks = tuple(range(b))
    for j in range(min(2, b), b+1):
        sets = list(combinations(blocks, j))
        for n in range(1, 5):
            for a in product(blocks, repeat=2*n):
                total = sum(hidden(a, J) for J in sets)
                assert total >= n*(comb(b-2, j-2) if b > 1 else 1)
                checks["partitions"] += 1

for b in range(2, 12):
    pairs = list(combinations(range(b), 2))
    for n in (1, 13, 57, 233):
        a = [u for i in range(n) for u in pairs[i % len(pairs)]]
        for j in range(2, min(b, 4)+1):
            for J in combinations(range(b), j):
                assert hidden(a, J) <= comb(j, 2) * ceil(n/comb(b, 2))
                checks["balanced"] += 1

# 0 drops a coordinate. 1 retains it as a predicted zero. 2 predicts one.
outcomes = []
for template in product(range(3), repeat=2):
    losses = []
    for high in (0, 1):
        if not template[high]:
            continue
        losses.append(sum(x > 0 and (x == 2) != (i == high)
                          for i, x in enumerate(template)))
    outcomes.append(tuple(losses))
    for q in range(11):
        # Exact bound for exp(-lambda)=q/10, scaled by 200.
        assert sum(q**k * 10**(2-k) for k in losses) <= 100 + q*q
        checks["laplace"] += 1

for n in range(1, 6):
    for seq in product(sorted(set(outcomes)), repeat=n):
        costs = Counter(sum(x) for x in product(*seq))
        assert sum(costs.values()) == prod(map(len, seq))
        for e in range(n+1):
            prob = sum(v for k, v in costs.items() if k <= e)/2**n
            assert prob <= exp(-(n-e)**2/(2*n)) + 1e-14
            checks["tail"] += 1

for g in range(2, 6):
    n = 2*g+6
    # Pairs span two blocks. Condition on enough zeros before the flip.
    for a in range(g+2, n-g-1):
        x = set(range(a)) | set(range(n+a, 2*n))
        z = x-{0}
        z.update(range(a, a+g))
        z.add(n+1)
        assert len(z) == n+g
        assert len([i for i in z if i < n]) == a+g-1
        assert n+1 in z and 0 not in z and n not in z
        checks["partners"] += 1
print(dict(checks))
