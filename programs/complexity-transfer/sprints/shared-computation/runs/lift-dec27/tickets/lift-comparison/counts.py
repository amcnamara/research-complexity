"""Exact count ratios and character Gram estimates on small blocks."""
from fractions import Fraction as F
from itertools import product
from math import comb


def balanced():
    checks = 0
    for n in range(101):
        for a in range(n//2 + 1):
            h = n-2*a
            r = [F(2**(2*a)*comb(h, k-a), comb(n, k)) for k in range(a, n-a+1)]
            assert max(r) == r[n//2-a]
            assert max(r) == F(2**(2*a) * comb(h, h//2), comb(n, n//2))
            for k in range(a, n-a):
                d = (n-a-k)*(k+1)
                b = (k-a+1)*(n-k)
                assert d-b == a*(n-2*k-1)
                assert r[k+1-a]*b == r[k-a]*d
                checks += 1
    print(checks, "adjacent conditional ratios through n=100")


def projected():
    # Given a fixed total count in one block, condition first on imbalance
    # positions, then compare with revealing the whole pattern at once.
    count = 0
    for n in range(1, 22):
        for k, h in product(range(n+1), repeat=2):
            for j in range(n-h+1):
                if not j <= k <= j+h:
                    continue
                diff = 2*j-(n-h)
                d = abs(diff)
                t = k-max(0, diff)
                ratio = F(2**(n-h)*comb(h, k-j), comb(n, k))
                first = F(2**d * comb(n-d, t), comb(n, k))
                remainder = F(2**(n-d-h) * comb(h, h//2), comb(n-d, (n-d)//2))
                assert ratio <= first*remainder
                count += 1
    print(count, "one-block bounds on entire projected patterns")


def schur():
    # Product marginals may have different biases. Test the weighted bound
    # for a mixture of two nonidentical product distributions.
    cases = 0
    for n in range(2, 9):
        b = F(1, 3)
        for d in range(1, n//2+1):
            z = F(1, 2)
            cap = (1+b*z)**(n-d) * (1+b/z)**d
            moments = [F((-1)**s, 3**s.bit_count())/4 + F(3, 4*5**s.bit_count())
                       for s in range(1 << n)]
            words = [s for s in range(1 << n) if s.bit_count() <= d]
            for s in words:
                assert sum(abs(moments[s ^ t])*z**(t.bit_count()-s.bit_count())
                           for t in words) <= cap
                cases += 1
    print(cases, "weighted character row bounds")


if __name__ == "__main__":
    balanced()
    projected()
    schur()
