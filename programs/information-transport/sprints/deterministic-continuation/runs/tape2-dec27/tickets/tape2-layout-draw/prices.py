"""Finite controls for the menu lower bound with abstract recoverable profiles."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
from math import comb


def menu_pay(prices, where, h):
    # Distinct words in a single profile, with integer multiplicities.
    groups = defaultdict(list)
    mask = sum(1 << i for i in where)
    for word, count in prices.items():
        groups[word & mask].append(count)
    return sum(sum(sorted(block, reverse=True)[:h]) for block in groups.values())


def check(n=3):
    laws = trials = sharp = many_profiles = 0
    for d in range(n+1):
        k = 1 << d
        for words in combinations_with_replacement(range(1 << n), k):
            laws += 1
            for split in (0, 1, n):
                profiles = defaultdict(lambda: defaultdict(int))
                for word in words:
                    profiles[word >> (n-split)][word] += 1
                for p in range(n+1):
                    # Use n as a common upper bound on every profile dimension.
                    subsets = list(combinations(range(n), p))
                    for h in (1, 2, 3):
                        pay = sum(max(menu_pay(c, s, h) for s in subsets)
                                  for c in profiles.values())
                        threshold = sum(comb(n, j) for j in range(p)) + (h-1)*comb(n, p)
                        top = max(h, threshold)
                        lower = min(h << p, (h*k + top - 1)//top)
                        assert pay >= lower
                        if k >= top << p:
                            assert pay >= h << p
                            sharp += pay == h << p
                        if not p:
                            assert pay >= min(h, k)
                        if split == n:
                            assert pay == k
                        many_profiles += len(profiles) > 1
                        trials += 1
    return laws, trials, sharp, many_profiles


if __name__ == "__main__":
    print("laws, tests, sharp in range, multiple profiles", check())
