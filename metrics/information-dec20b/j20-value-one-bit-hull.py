"""Finite controls for one-bit six-cycle recognition. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, log


def partition(m):
    # Large delta=1 for a nontrivial finite flattening check.
    bins = []
    start = 0
    while start <= m:
        shell = 1 << ((1+min(start, m-start)).bit_length()-1)
        length = 1
        while length < isqrt(shell) and start+length <= m:
            a = start+length
            if (a <= m//2) != (start <= m//2):
                break
            if (1+min(a, m-a)).bit_length() != shell.bit_length():
                break
            length += 1
        bins.append(range(start, start+length))
        start += length
    return bins


def columns():
    tests = 0
    for m in (10, 19, 36, 63, 128):
        bins = partition(m)
        f = [isqrt(1+min(a, m-a)) for a in range(m+1)]
        for b in range(m+1):
            h = [(comb(m, a)*b**a*(m-b)**(m-a))**3 for a in range(m+1)]
            total = sum(h)
            variation = sum(min(f[a], f[a+1])*abs(h[a]-h[a+1]) for a in range(m))
            assert variation <= 2*f[b]*h[b]+total
            flat = sum(sum(abs(h[a]*len(t)-sum(h[i] for i in t)) for a in t)
                       * F(1, len(t)) for t in bins)
            assert flat <= variation
            first = m//4
            stop = first+2*(m//4)
            heavy = sum(max(h[i], h[i+1]) for i in range(first, stop, 2))
            assert 2*heavy <= total+2*max(h[first:stop])
            tests += 1
    return tests


def validation():
    tests = 0
    for size in (1, 2, 8, 21):
        for i, j in product(range(11), repeat=2):
            p, q = F(i, 10), F(j, 10)
            v = sum(comb(size, t)*p**t*(1-p)**(size-t)*min(q, F(t, size))
                    for t in range(size+1))
            assert v <= min(p, q)
            assert size*(v-min(p, q))**2 <= p*(1-p)
            tests += 1
    return tests


def adaptive():
    # Enumerate every deterministic depth-two decision tree on four cells.
    # Test the sharper forms with denominator (1-delta)^2.
    delta = 0.75
    signs = list(product((-1, 1), repeat=2))
    laws = [[(1+s*d*delta)/4 for d in z for s in (1, -1)] for z in signs]
    laws.append([0.25]*4)
    response = [[sum(x*y for x, y in zip(p, a)) for p in laws]
                for a in product((0, 1), repeat=4)]

    def kl(u, v):
        return sum(x*log(x/y) for x, y in zip(u, v) if x)

    count = 0
    factor = delta**2/(1-delta)**2
    for r, lo, hi in product(response, repeat=3):
        transcript = [[(1-a)*(1-b), (1-a)*b, a*(1-c), a*c]
                      for a, b, c in zip(r, lo, hi)]
        reverse = sum(kl(transcript[-1], t) for t in transcript[:4])/4
        assert reverse <= 2*factor/2 + 1e-10
        for z in range(4):
            neighboring = sum(kl(transcript[z], transcript[z ^ d]) for d in (1, 2))
            assert neighboring <= 8*factor/2 + 1e-10
        count += 1
    return count


if __name__ == "__main__":
    print(columns(), "columns,", validation(), "validation laws,", adaptive(), "adaptive trees")
