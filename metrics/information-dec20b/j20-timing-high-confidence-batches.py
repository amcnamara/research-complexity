"""Enumerate small random-window experiments and their adaptive transcripts."""
from fractions import Fraction as Q
from itertools import product
from math import log


def experiment(q, rounds):
    d = q**rounds
    m = 2**d
    total = 0
    divergence = 0.
    wrong = Q(0)
    observed = Q(0)
    for end in range(d):
        # The terminal depth is end+1. A round knows only the left
        # endpoint of the subwindow selected by the reference.
        starts = [end//q**k*q**k for k in reversed(range(rounds))]
        for x in range(m):
            token = (x >> (d-end-1)) & 1

            def mean(depth, cut):
                size = 2**(d-depth)
                first = x//size*size
                return Q(2, 5)+Q(min(size, max(0, cut-first)), 5*size)

            for transcript in product([0, 1], repeat=rounds):
                ref, true = Q(1), Q(1)
                lo, hi = 0, m
                for bit, start in zip(transcript, starts):
                    cut = (lo+hi)//2
                    a, b = mean(start, cut), mean(end+1, cut)
                    ref *= a if bit else 1-a
                    true *= b if bit else 1-b
                    if bit:
                        hi = cut
                    else:
                        lo = cut
                guess = ((lo+hi)//2) >> (d-end-1) & 1
                if guess != token:
                    wrong += ref
                    observed += true
                divergence += float(ref)*log(float(ref/true))
                total += 1
    assert wrong/(m*d) == Q(1, 2)
    err = float(observed/(m*d))
    div = divergence/(m*d)
    assert -.5*log(4*err*(1-err)) <= div + 1e-10 <= 2*rounds/q
    return total, err, div


if __name__ == "__main__":
    for args in [(3, 1), (2, 2), (2, 3)]:
        print(args, experiment(*args))
