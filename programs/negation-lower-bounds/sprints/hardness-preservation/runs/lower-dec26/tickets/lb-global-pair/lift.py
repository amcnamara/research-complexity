"""Exact tests of both extremal completions of the threshold recurrence."""
from itertools import combinations
from math import comb


def subsets(n, k):
    return [sum(1 << i for i in e) for e in combinations(range(n), k)]


def lift(n, t, d):
    # Choose one weight-t positive. Every larger negative must miss
    # some bit of it. Permuting bit positions covers other choices.
    target = (1 << t) - 1
    rows = [target] + [y for y in subsets(n, t+d) if y & target != target]
    seen = ties = 0
    for z in rows:
        is_pos = z == target
        table = {}
        for k in reversed(range(d+1)):
            for s in subsets(n, k):
                promised = s & z == 0 if is_pos else s & z == s
                if not promised:
                    # Worst possible value for the parent.
                    table[s] = not is_pos
                    continue
                if k == d:
                    assert (z & ~s).bit_count() == t
                    table[s] = (z & ~s) == target
                else:
                    score = sum(table[s | (1 << i)] for i in range(n)
                                if not (s >> i & 1))
                    table[s] = score >= n-t-k
                    ties += score == n-t-k-int(not is_pos)
                seen += 1
                assert table[s] == is_pos
        assert len(table) == sum(comb(n, j) for j in range(d+1))
        assert table[0] == is_pos
    return seen, ties


if __name__ == "__main__":
    tests = [lift(n, t, d) for n in range(1, 10)
             for t in range(n+1) for d in range(n-t+1)]
    print("promised states and tight comparisons:", tuple(map(sum, zip(*tests))))
