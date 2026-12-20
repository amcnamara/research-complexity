"""Finite checks of graph covariances, message posteriors and multi-bit flips."""
from collections import Counter
from itertools import combinations
from math import comb, log2


def overlap():
    # Ordered pairs, with diagonal terms and arbitrary selected edge subfamilies.
    n = 6
    graphs = [
        [3, 6, 12, 24, 48, 33],
        [7, 11, 13, 14, 56, 7],
        [1, 2, 4, 8, 16, 32],
    ]
    count = 0
    for edges in graphs:
        k = edges[0].bit_count()
        for keep in range(1 << n):
            sub = [e for e in edges if not e & ~keep]
            missed = [sum(not (a & e) for e in sub) for a in range(1 << n)]
            centered = sum(((x << k)-len(sub))**2 for x in missed)
            exact = sum((1 << (e & f).bit_count()) - 1 for e in sub for f in sub)
            assert centered == (exact << n)
            count += 1
    return count


def posterior():
    # Five unobserved letters with q=1/8 for a small exact control.
    # X is fair, and Alice sends one bit with probability depending on the word.
    n = 5
    full = (1 << n)-1
    records = arrows = merged = 0
    for message in range(2):
        joint = Counter()
        for x in range(1 << n):
            p = (x*x + 3*x + 1) % 11
            for w in range(1 << n):
                joint[x, w] = (p if message else 11-p) * 7**(n - (x ^ w).bit_count())
        for guess in [0, 3, 10, 21, 31]:
            incoming = Counter()
            for w in range(1 << n):
                total = sum(joint[x, w] for x in range(1 << n))
                for i in range(n):
                    wrong = sum(joint[x, w] for x in range(1 << n) if (x ^ w) >> i & 1)
                    if wrong * 16 < total:
                        break
                else:
                    good = full ^ (w ^ guess)
                    enough = 0
                    for x in range(1 << n):
                        source = joint[x, w]
                        indices = [i for i in range(n) if good & (x ^ w) & (1 << i)]
                        if indices:
                            enough += source
                        for i, j in combinations(indices, 2):
                            image = w ^ (1 << i) ^ (1 << j)
                            assert joint[x, image] == source * 7**2
                            incoming[x, image] += 1
                            arrows += 1
                    if good.bit_count() * 2 >= n:
                        assert 32*enough >= total
                    records += 1
            for (x, image), mult in incoming.items():
                assert mult <= comb((guess ^ image).bit_count(), 2)
                merged += mult > 1
    assert merged > 0
    return records, arrows, merged


def parameters():
    # Exercise the actual q with k specified as an integer. No simulation at n=2^k.
    inv = 1 << 2048
    checked = 0
    for r in [1, 2, 3, 8, 17, 32]:
        for k in [128*r*inv, 128*(r+1)*inv-1]:
            assert k // (128*inv) == r
            for N in [(k+7)//8, k//4, k//2, k]:
                top = (N + 5*inv-1)//(5*inv)
                bottom = N//32+r
                assert (inv-1)**r * comb(top, r) >= (1 << r) * comb(bottom, r)
                checked += 1
    assert 3/8 - (7/8)*log2(7/8) < .6
    return checked


if __name__ == "__main__":
    print("Avoidance variances:", overlap())
    print("Posterior records, flips, multiple predecessors:", posterior())
    print("Exact ratios at specified noise:", parameters())
