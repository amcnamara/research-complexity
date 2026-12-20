"""Exact copy source, off-support score and full-column versus grouped responses."""
from fractions import Fraction as F
from itertools import product
from math import prod


def check(n, power):
    rare = F(1, 2**power)
    w = ((1-rare)*F(2, 5), (1-rare)*F(3, 5), rare)
    # F gives no weight to the rare path. Rank two at every cut.
    assert sum(abs(x-y) for x,y in zip(w, (F(2,5),F(3,5),0))) == 2*rare
    # All suffix labels collapsed. G emits independently from the true marginal.
    def h(word):
        return -1 if len(set(word)) == 1 else 1
    def value(prefix):
        r = n-len(prefix)
        return sum(h(prefix+s)*prod(w[i] for i in s) for s in product(range(3), repeat=r))
    gap = (value(())+1)/2
    assert gap == 1-sum(x**n for x in w)
    increments = []
    for t in range(1,n):
        a = [[value((i,)*t+(j,)) for j in range(3)] for i in range(3)]
        delta = sum(w[i]*(a[i][i]-sum(w[j]*a[i][j] for j in range(3)))
                    for i in range(3))/2
        assert delta == -sum(x**(n-t)*(1-x) for x in w)
        increments.append(delta)
        # At full support of F each positive posterior is deterministic.
        # No need to see a training sample of the rare word.
        assert max(abs(a[i][j]-1) for i in range(2) for j in range(3)) > 0
    assert sum(increments) == -gap
    assert value((0,1)) == 1
    # The prefix test has zero grouped response and full response 3/4.
    f = (F(3,4), -F(1,2), F(0))
    assert F(2,5)*f[0]+F(3,5)*f[1] == 0
    assert max(map(abs, f[:2])) == F(3,4)


def kraus(a, b):
    # Numerators of rational amplitudes, denominator b.
    return [2**(j//2) for j in range((a*b).bit_length()) if ((a*b)>>j)&1
            for _ in range(1+(j%2))]


if __name__ == "__main__":
    for n,power in product(range(2,7), (2,19,257,1200)):
        check(n,power)
    print("20 discontinuous tests and 60 telescoping increments")
    count = 0
    for b in range(1,128):
        for a in range(b+1):
            nums = kraus(a,b)
            assert sum(x*x for x in nums) == a*b
            assert len(nums) <= 4*b.bit_length()
            count += 1
    print(count, "rational amplitude decompositions")
