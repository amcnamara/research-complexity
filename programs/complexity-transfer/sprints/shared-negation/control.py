"""Integer checks for the weighted prefix calculation, independent of any host."""
from itertools import combinations


def check(k):
    words = range(1 << k)
    count = 0
    # One test per basis prefix proves equality for any linear combination.
    for depth in range(k+1):
        for prefix in range(1 << depth):
            group = {x for x in words if x >> (k-depth) == prefix}
            assert len(group) == 1 << (k-depth)
            for r in range(depth, k+1):
                grid = {x << (k-r) for x in range(1 << r)}
                assert len(grid & group) == 1 << (r-depth)
    scores = [sum((1 + d) * ((x >> (k-d)) % 3 != 1)
                  for d in range(k+1)) for x in words]
    budget = sum((1 + d) * (1 << (k-d))
                 for d in range(k+1) for u in range(1 << d) if u % 3 != 1)
    assert sum(scores) == budget
    for size in range(1, len(words)+1):
        for seq in combinations(reversed(words), size):
            assert sum(scores[x] for x in seq) <= budget
            chosen = set(seq)
            assert sum(x in chosen for x in words) == size
            count += 1
    return count


if __name__ == "__main__":
    print(sum(check(k) for k in range(5)), "distinct descending sequences passed.")
