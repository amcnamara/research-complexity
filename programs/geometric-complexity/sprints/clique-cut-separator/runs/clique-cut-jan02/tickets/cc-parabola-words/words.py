"""Exact tests of the signed bound, with costs in units of six."""
from itertools import combinations, product
from random import Random

m = 8
pairs = list(combinations(range(m), 2))
triples = list(combinations(range(m), 3))
rows = [[int(i in e and j in e) for i, j in pairs] + [1] for e in triples]
words = list(product((0, 1), repeat=m))
rng = Random(702)


def prefix_test(mono):
    w = [rng.choice((0, 2, 5, 10**55)) for _ in triples]
    order = sorted(range(len(w)), key=w.__getitem__, reverse=True)
    score = [3 if bit else -4 for bit in mono]
    best = running = 0
    for t in order:
        running += score[t]
        best = max(best, running)
    for z in (0, 1, 4, 10**70):
        assert sum(score[t]*min(6, w[t]*z) for t in order) <= 6*best


def signed_test():
    total = count = 0
    for n, x in enumerate(words):
        mono = [int(len({x[i] for i in t}) == 1) for t in triples]
        prefix_test(mono)
        for change in (0, (-1)**n*10**60):
            # A multiple of sum of edge indicators minus three times mass.
            g = [3*int(x[i] == x[j])-1+change for i, j in pairs]+[-3*change]
            for row, bit in zip(rows, mono):
                pos = [v*max(0, a) for v, a in zip(row, g)]
                neg = sum(v*max(0, -a) for v, a in zip(row, g))
                assert sum(pos)-neg == 6*bit
                assert sum(min(6, p) for p in pos) >= 6*bit
                if not bit and not change:
                    assert neg == 2
                    total += neg
                count += 1
    assert total*4 == 6*len(triples)*len(words)
    print("words, triples, signed checks", len(words), len(triples), count)


if __name__ == "__main__":
    signed_test()
