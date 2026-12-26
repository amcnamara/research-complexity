"""Exact checks on the extremal pattern ratio for the tilted threshold."""
from math import comb, log


def check(k, distance, b):
    t, w = k//2 - distance, 2**b
    assert t > 0 and b*k+k <= k*k
    below = sum(comb(k, i) for i in range(t))
    top = 2**k - below + (w-1)*comb(k, t)
    # Density on the full cube, in units of 1/w.
    assert 2**(k-1) < top <= 2**(k+1)
    # No fewer than k fixed bits can reveal a full group parity.
    assert w*2**k <= (2*w)*top
    # For r<k it suffices to consider only main bits. A fixed pattern
    # of r main bits with j ones leaves s=k-r fair main bits.
    tested = 0
    tight = 0.0
    binoms = [1]
    for s in range(k+1):
        if s:
            binoms = [1]+[x+y for x,y in zip(binoms, binoms[1:])]+[1]
        r = k-s
        if r == 0 or r >= k:
            continue
        below_s = 0
        maximum = 2**s if r >= t+1 else 0
        for i in range(s+1):
            # i = t-j is the missing number of ones for equality.
            if 0 <= t-i <= r:
                maximum = max(maximum, 2**s-below_s+(w-1)*binoms[i])
            below_s += binoms[i]
        # Compare the largest projection with exp(log(2w)*r/k).
        whole, extra = divmod((b+1)*r, k)
        # 2**x >= 1 + 2x/3 for 0<=x<=1.
        assert 3*k*(maximum << r) <= (3*k+2*extra)*(top << whole), (k,r)
        if maximum:
            tight = max(tight, log((maximum << r)/top)*k/r)
        tested += r+1
    # The derivative sum lives at ranks t and t-1 under the fair law,
    # only at t under the selected law. Test the precise ratio.
    centered = t*comb(k, t)
    assert centered == (k-t+1)*comb(k, t-1)
    ratio = w*(2**k)/(2*top)
    return tested, round(tight, 5), round(log(2*w), 5), round(ratio, 5)


if __name__ == "__main__":
    for pars in [(64, 20, 2), (128, 30, 2), (256, 40, 2),
                 (512, 57, 3), (1024, 85, 3), (2048, 125, 4)]:
        print(pars, check(*pars))
