"""Exhaust transcripts of small adaptive observation trees and law cut identities."""

from collections import Counter
from itertools import combinations, product
from math import comb


def path(seed, reply):
    free, b, e = list(range(12)), set(), set()
    for z in reply:
        k = (seed + sum(b)*3 + sum(e)*5 + len(free)**2) % len(free)
        (b if z else e).add(free.pop(k))
    return frozenset(b), frozenset(e)


def calls():
    total = 0
    for seed in range(12):
        for j in range(3, 11):
            for q in (2, 3):
                through = {}
                indices = set()
                count = Counter()
                for reply in product((0, 1), repeat=j):
                    b, e = path(seed, reply)
                    if len(b) >= q:
                        last = [i for i, v in enumerate(reply) if v][q-1]
                        prefix = reply[:last+1]
                        key = path(seed, prefix)[0]
                        assert through.setdefault(key, prefix) == prefix
                        continue
                    for u in range(q+1):
                        for c in combinations(e, u):
                            a = b.union(c)
                            assert (a, b) not in indices
                            indices.add((a, b))
                            count[a] += 1
                            total += 1
                assert all(z <= 1 << len(a) for a, z in count.items())
                assert len(through) == comb(j, q)
    return total


def cuts():
    count = 0
    n, a = 10, 3
    for x, y in product(range(a, a+5), repeat=2):
        score = sum(int(x-(i < x) >= a)-int(y-(i < y) >= a+4)
                    for i in range(n))
        assert score >= 4
        for q in range(4):
            for w in range(1, 5):
                diff = 0
                for I in combinations(range(n), q):
                    xl = x-sum(i < x for i in I)
                    yl = y-sum(i < y for i in I)
                    diff += sum(int(xl+w >= j)-int(yl >= j) for j in range(a-q+1, a+5+w))
                    count += 1
                assert diff*n == comb(n, q)*(n*w-(n-q)*(y-x))
    return count


if __name__ == "__main__":
    print("calls", calls(), "cuts", cuts())
