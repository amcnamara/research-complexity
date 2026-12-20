"""Integer checks for the exact rival tilt and its geometric tail.

A fixed output with n odd letters only permits matches at those positions.
The common even factor cancels, so every threshold reduces to an integer
match count. The program tests every reachable threshold separately.
"""
from math import comb


def test(n):
    raw = [comb(n,k)*3**(n-k) for k in range(n+1)]  # denominator 4^n
    tilted = [comb(n,k)*11**k*9**(n-k) for k in range(n+1)]  # denominator 20^n
    assert sum(raw) == 4**n
    assert sum(tilted) == 20**n
    largest = max(tilted)
    if n:
        assert n*largest**2 <= 4*20**(2*n)
    tail = 0
    for j in range(n,-1,-1):
        tail += raw[j]
        # Divide each raw weight by its expectation (5/3)^n.
        ratio = 3**(n-j)*11**j
        assert raw[j]*ratio == tilted[j]
        # Sum from j up. Consecutive reciprocal weights have ratio 3/11.
        assert 8*tail*ratio <= 11*largest
    return n+1


def sender(r):
    # Counts under the normalized raw sender, denominator 40^r.
    mass = first = second = 0
    for n in range(r+1):
        for k in range(n+1):
            count = comb(r,n)*comb(n,k)*20**(r-n)*11**k*9**(n-k)
            mass += count
            first += count*n
            second += count*k
    assert mass == 40**r
    assert first*2 == r*mass
    assert second*40 == 11*r*mass


if __name__ == "__main__":
    sizes = list(range(257))+[512,1024]
    print("rival sizes and thresholds:",len(sizes),sum(test(n) for n in sizes))
    for r in range(1,65):
        sender(r)
    print("raw sender normalization and count means passed through 64 blocks")
