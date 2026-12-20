"""Exact checks for posterior miss concentration."""
from fractions import Fraction as F
from itertools import combinations_with_replacement


def moments(weights, masks, size, keep):
    q = max(sum(w for w, mask in zip(weights, masks) if mask >> i & 1)
            for i in range(size))
    miss = 1-keep
    first = second = 0
    for t in range(1 << size):
        p = keep**t.bit_count() * miss**(size-t.bit_count())
        m = sum(w for w, mask in zip(weights, masks) if mask & t == 0)
        first += p*m
        second += p*m*m
    formula = sum(w*miss**mask.bit_count() for w, mask in zip(weights, masks))
    cov = sum(w*v*(miss**(a|b).bit_count()-miss**(a.bit_count()+b.bit_count()))
              for w, a in zip(weights, masks) for v, b in zip(weights, masks))
    assert first == formula
    assert 0 <= second-first**2 == cov <= q


def main():
    count = 0
    for masks in combinations_with_replacement(range(16), 3):
        for keep in (F(1, 4), F(1, 16), F(1, 64)):
            moments([F(1, 7), F(2, 7), F(4, 7)], masks, 4, keep)
            count += 1
    print(count, "posterior variances")
    # Powers of two bound exp(-L) at the threshold. Test constants
    # using the least thinning fraction, where the losses are largest.
    for n in (256, 512, 1024):
        delta = F(1, 2**n)
        lam = F(1, 2**(n//4))
        tau = F(1, 2**(n//8))
        eta = 32*delta/lam
        assert eta/tau**2 <= lam/16
        assert 512*delta/tau <= lam/16
        assert 2*F(1, 2**(n//16))+eta <= F(1, 4)
    print("small-parameter losses passed")


if __name__ == "__main__":
    main()
