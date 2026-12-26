"""Finite check of the class quantifiers, conditional combinatorial model."""
from itertools import combinations
from math import comb, prod


def changeable():
    # Choose one element from each of six pairs with even parity.
    return [frozenset((i, (word >> i) & 1) for i in range(6))
            for word in range(64) if word.bit_count() % 2 == 0]


def check():
    cheap, groups, cap = 4, 3, 8
    inc = [1]*cheap + [3]*groups
    counts = [1]*cheap + [6]*groups
    blocks = range(len(counts))
    affordable = []
    for num in range(len(counts)+1):
        for S in combinations(blocks, num):
            cost = prod(comb(inc[j]+counts[j], inc[j]) for j in S)
            if cost <= cap:
                assert all(i < cheap for i in S)
                affordable.append(frozenset(S))
    pos = []
    neg = []
    for v in changeable():
        # Each of the last three blocks has four shared positive coordinates.
        pos.append([frozenset((0,)) for _ in range(cheap)] + [
            frozenset(range(4)) | {4+2*(i % 2)+j for i, j in v if i//2 == b}
            for b in range(groups)])
        neg.append([frozenset((0, 1)) for _ in range(cheap)] + [
            frozenset(range(20, 27)) | {27+2*(i % 2)+j for i, j in v if i//2 == b}
            for b in range(groups)])
    assert all([len(set(row[i])) for i in blocks] == counts for row in pos)
    assert all([len(row[i])-counts[i] for i in blocks] == inc for row in neg)
    tested = comparisons = 0
    for S in affordable:
        for T in affordable:
            observed = S | T
            assert sum(inc[j] for j in blocks if j not in observed) >= 9
            for j in observed:
                assert all(x[j] == pos[0][j] for x in pos)
                assert all(pos[0][j] <= y[j] for y in neg)
            for side in (pos, neg):
                for x, y in combinations(side, 2):
                    assert sum(len(x[i] ^ y[i]) for i in blocks if i not in observed) >= 4
                    comparisons += 1
            tested += 1
    for v in pos:
        for w in neg:
            assert all(not v[j] <= w[j] for j in range(cheap, cheap+groups))
    print("lists, allowed pairs, residual distance checks", len(affordable), tested, comparisons)


if __name__ == "__main__":
    check()
