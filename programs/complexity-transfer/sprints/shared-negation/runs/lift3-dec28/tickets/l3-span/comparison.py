"""Small exhaustive controls. No files or network required."""

from collections import Counter
from itertools import combinations, product
from math import comb


def pairs():
    masks = 0
    for d in range(1, 7):
        full = (1 << d) - 1
        bases = [x | ((full ^ x) << d) for x in range(1 << d)]
        for s in range(1 << (2*d)):
            masks += 1
            seen = (s | (s >> d)) & full
            observations = [z & seen for z in range(1 << d)]
            fibers = Counter(observations)
            r = seen.bit_count()
            assert len(fibers) == 1 << r and set(fibers.values()) == {1 << (d-r)}
            assert any(s & b == b for b in bases) == (seen == full)
            if s.bit_count() == d and seen == full:
                assert sum(s & b == b for b in bases) == 1
    return masks


def multicast():
    # Six pairs on four positions. For iid masks condition on shared rows.
    pairs = list(combinations(range(4), 2))
    counts = [sum(a[i] != a[j] and a[i] != 0 and a[j] != 0 for i, j in pairs)
              for a in product(range(4), repeat=4)]
    assert max(counts) < 6
    assert sum(c**6 for c in counts) * 18432 == 1043 * len(counts) * 6**6
    # Every binary two-by-four and three-by-six array has a deficient mask
    # of the specified size. Count zeros of all nonzero forms directly.
    minima = []
    for d in (2, 3):
        bound = d - 2 + (d + 4)//3
        smallest = min(max(sum((f & a).bit_count() % 2 == 0 for a in vectors)
                           for f in range(1, 1 << d))
                       for vectors in combinations_with_repetitions(d))
        assert smallest >= bound
        minima.append(smallest)
    return minima


def combinations_with_repetitions(d):
    from itertools import combinations_with_replacement
    return combinations_with_replacement(range(1 << d), 2*d)


class Gates:
    """Topologically counted AND, OR and NOT evaluations for a single input."""
    def __init__(self):
        self.size = self.nots = 0

    def both(self, a, b):
        self.size += 1
        return a & b

    def either(self, a, b):
        self.size += 1
        return a | b

    def invert(self, a):
        self.size += 1
        self.nots += 1
        return 1-a

    def union(self, values):
        x = values[0]
        for y in values[1:]:
            x = self.either(x, y)
        return x

    def thresholds(self, x):
        table = [1] + [0]*len(x)
        for i, bit in enumerate(x, 1):
            for j in reversed(range(1, i+1)):
                table[j] = self.either(table[j], self.both(table[j-1], bit))
        return table


def accounting():
    cases = 0
    for p in range(1, 12):
        for x in product((0, 1), repeat=p):
            g = Gates()
            thresholds = g.thresholds(x)
            assert thresholds == [int(sum(x) >= j) for j in range(p+1)]
            assert g.size == p*(p+1)
        for width in range(1, p+2):
            blocks = (p+width)//width
            h = (blocks-1).bit_length()
            Q = 1 << h
            for count in range(p+1):
                g = Gates()
                table = g.thresholds([1]*count + [0]*(p-count))
                flags = [1]
                while len(flags) < Q:
                    half = Q//(2*len(flags))
                    mids = [(2*i+1)*half*width for i in range(len(flags))]
                    go = g.union([g.both(flag, table[j] if j <= p else 0)
                                  for flag, j in zip(flags, mids)])
                    stay = g.invert(go)
                    flags = [g.both(flag, choice) for flag in flags for choice in (stay, go)]
                assert sum(flags) == 1 and flags[count//width]
                outputs = [int(i == count//width) for i in range(Q)]
                assert g.union([g.both(a, b) for a, b in zip(flags, outputs)]) == 1
                assert g.nots == h and g.size <= p*(p+1)+6*Q+h
                cases += 1
    for T in range(1, 60, 2):
        # p = 3/4, gap 1/4. Verify the exact majority tail <= (sqrt(3)/2)^T.
        tail = sum(comb(T, i)*3**i for i in range(T//2+1))
        assert tail**2 <= 12**T
    return cases


if __name__ == "__main__":
    print("duplicate masks:", pairs())
    print("minimum largest zero counts:", multicast())
    print("selector cases:", accounting())
