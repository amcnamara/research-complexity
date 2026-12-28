"""Integer checks for the conditional transfer. No execution of a source table."""
from math import isqrt


def ceil_log2(x):
    return (x-1).bit_length()


def scale(R, u, v):
    # f = ceil((1+u/v) log R) + ceil(sqrt(ceil(log R))) for R >= 2
    return (ceil_log2(R**(u+v))+v-1)//v + 1+isqrt(ceil_log2(R)-1)


def timer(n):
    # Figure 12 for n >= 2. The two initial marks are at their origins.
    size, ticks = 1, 3
    for _ in range(n-2):
        ticks += 1 + (size-1) + 1 + (size-1) + 1 + (2*size-1)
        size *= 2
    return ticks+1


def charge(K, ell, j):
    a = ell-2*K-2*j-2
    return 0 if a < 0 else 1 << a


def mixed(K, ell, counts, first):
    return sum(c for j, c in enumerate(counts) if charge(K, ell, j) >= first[j])


def checks():
    trials = 0
    for r in [1, 2, 3, 8, 13, 42, 97]:
        for K in [9, 40, 53, 137]:
            for f in [3, 4, 6, 11, 20]:
                B = 1 << f
                ell = 2*K+2*r+f+2
                assert charge(K, ell, r) == B
                assert charge(K, ell-2, r) == B//4
                assert charge(K, ell, r+1) == B//4
                assert charge(K, ell-2, r-1) == B
                # Include the final feasible j and one infeasible value.
                J = range(r+f//2+2)
                for first in ([B//4+1]*len(J), [B//2]*len(J), [B]*len(J),
                              [B//2+j % (B//2+1) for j in J]):
                    for counts in ([0]*len(J), [1]*len(J), [1 << j for j in J],
                                   [(17*j+5) % ((1 << j)+1) for j in J]):
                        x, y = (mixed(K, n, counts, first) for n in [ell, ell-2])
                        assert x == sum(counts[:r+1]) and y == sum(counts[:r])
                        assert x-y == counts[r]
                        trials += 1
                # The strict lower and weak upper endpoints matter.
                only = [int(j == r) for j in J]
                for lost in [B//4, B+1]:
                    assert (mixed(K, ell, only, [lost]*len(J))
                            - mixed(K, ell-2, only, [lost]*len(J))) == 0
    return trials


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    for n in range(2, 121):
        assert timer(n) == 1 << n
        assert 1+2+sum(1 << j for j in range(1, n))+1 == timer(n)+2
    print("Cost of Figure 12 checked through n=120, expression (2) excess = 2")
    print(checks(), "adjacent-frame checks with valid endpoint ranges")
    for u, v in [(1, 1), (1, 7), (4, 5), (7, 3)]:
        for t in range(2, 101):
            R = 1 << (v*t)
            extra = isqrt(v*t-1)+1
            assert scale(R, u, v) == (v+u)*t+extra
            assert (extra-1)**2 < v*t <= extra**2
            # On a word of length j=r-1, the blank scan succeeds at r.
            H = R//2
            assert H < R-1 <= 4*H
    print("Rounding and shorter-word comparison passed")
