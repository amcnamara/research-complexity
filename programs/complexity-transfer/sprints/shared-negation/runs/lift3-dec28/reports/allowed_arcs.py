"""Finite controls for direct NOT dependencies and the uniform padding price."""

from itertools import combinations


def control(k):
    bits = [1 << i for i in reversed(range(k))]
    pairs = list(combinations(bits, 2))
    n = 1 << k
    best = [0]*(k+1)
    checks = 0
    for edges in range(1 << len(pairs)):
        pred = {i: 0 for i in bits}
        for t, (i, j) in enumerate(pairs):
            if edges >> t & 1:
                pred[j] |= i
        bad = [(1 << x) | (1 << y) for x, y in combinations(range(n), 2)
               if any(x & ~y & j and not y & ~x & pred[j] for j in bits)]
        # Enumerate subsets in their forced lexicographic order.
        cap = 0
        chosen = []
        for mask in range(1, 1 << n):
            if mask.bit_count() <= cap or any(mask & pair == pair for pair in bad):
                continue
            chosen = [x for x in range(n) if mask >> x & 1]
            cap = len(chosen)
        deg = max((a.bit_count() for a in pred.values()), default=0)
        for d in range(deg, k+1):
            best[d] = max(best[d], cap)
        if not edges:
            assert cap == k+1
        if k and all(pred[j] == (2*j) % n for j in bits):
            assert cap == 2*k
        for P in range(1, 34):
            length = min(P+1, cap)
            g = 1 + P//length
            words = chosen[:length]
            for x in range(P+1):
                actual = 0
                for j in bits:
                    if any(i*g <= x and u & j and not (actual & pred[j] & ~u)
                           for i, u in enumerate(words)):
                        actual |= j
                live = [i for i, u in enumerate(words) if actual == u]
                assert live == [x//g]
                padding = P-g*live[0]
                assert 0 <= padding <= P and P <= x+padding < P+g
                checks += 1
    assert best == [(1 << d)*(k-d+1) for d in range(k+1)]
    return 1 << len(pairs), best, checks


if __name__ == "__main__":
    for length in range(5):
        print(length, control(length))
