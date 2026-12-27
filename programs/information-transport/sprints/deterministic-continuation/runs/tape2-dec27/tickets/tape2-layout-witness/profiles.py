"""Check optimal literal profiles against all mixed choices in small products."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

stats = Counter()


def optimum(q, weights):
    # Minimum remaining number of arrangements. Include redundant queries.
    dp = {0: 1}
    for h in weights:
        nxt = {}
        for r in range(q+1):
            for a in range(max(0, r+h-q), min(r, h)+1):
                rem = comb(q-r, h-a)
                for prior, count in dp.items():
                    key = r + prior
                    value = count*rem
                    if key not in nxt or nxt[key] > value:
                        nxt[key] = value
        dp = nxt
    return dp


def sweep(q, weights, r):
    left = r
    product_count = 1
    for b in sorted(min(h, q-h) for h in weights):
        used = min(left, b)
        left -= used
        product_count *= comb(q-used, b-used)
    return product_count


def check_order():
    for q in range(1, 11):
        for weights in combinations_with_replacement(range(q+1), 4):
            dp = optimum(q, weights)
            previous = prod(comb(q, h) for h in weights)
            stats['profiles'] += 1
            for r in range(q*len(weights)+1):
                count = sweep(q, weights, r)
                assert dp[r] == count
                if r and previous > 1:
                    assert 2*count <= previous
                previous = count
                stats['budgets'] += 1
    assert sweep(8, (1, 4), 1) == comb(8, 4)
    assert comb(8, 1)*comb(7, 3) > sweep(8, (1, 4), 1)


def restrictions():
    # Test exact matching probability for a fixed possible positive.
    for q in range(1, 8):
        for h in range(q+1):
            target = set(range(h))
            for a, b in product(range(h+1), range(q-h+1)):
                hits = total = 0
                for ones in combinations(range(q), h):
                    zeros = set(range(q)).difference(ones)
                    for plus, minus in product(combinations(ones, a), combinations(zeros, b)):
                        total += 1
                        hits += target.issuperset(plus) and target.isdisjoint(minus)
                assert hits*comb(q,h) == total*comb(q-a-b, h-a)
                stats['tests'] += total
                stats['types'] += 1


def tree():
    # Adaptive interleaving of two row streams. Revealed locations and row
    # depend on earlier answers. Compare actual leaf sizes to residual volumes.
    for q in range(2, 7):
        for h1, h2 in product(range(q+1), repeat=2):
            for depth in range(1, 2*q+1):
                leaves = Counter()
                for left, right in product(combinations(range(q), h1), combinations(range(q), h2)):
                    rows = (left, right)
                    available = [list(range(q)), list(range(q))]
                    answers = []
                    state = 1
                    for t in range(depth):
                        row = state % 2
                        if not available[row]:
                            row = 1-row
                        i = available[row].pop(state % len(available[row]))
                        answer = int(i in rows[row])
                        answers.append((row, i, answer))
                        state = (3*state+t+answer) % 17
                    leaves[tuple(answers)] += 1
                assert len(leaves) <= 2**depth
                for trace, count in leaves.items():
                    residual = 1
                    for j, h in enumerate((h1, h2)):
                        bits = [z for i, _, z in trace if i == j]
                        residual *= comb(q-len(bits), h-sum(bits))
                    assert residual == count
                stats['trees'] += 1
                stats['leaves'] += len(leaves)


if __name__ == '__main__':
    check_order()
    restrictions()
    tree()
    print(dict(sorted(stats.items())))
