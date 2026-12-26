"""Numerical checks for the quantile repairs and their boundary cases."""
from itertools import product, combinations_with_replacement
from math import comb


def checks():
    rows = top = ties = 0
    for K in (1, 2, 3, 4):
        for m in range(1, 8):
            for scores in combinations_with_replacement(range(2*K),m):
                for f in (0,1):
                    up = [j+(j%2 != f) for j in scores]
                    keep = [2*(j//2)+f for j in scores]
                    overflow = up.count(2*K)
                    assert overflow == (scores.count(2*K-1) if not f else 0)
                    for h in range(1,m+1):
                        j = scores[-h]
                        assert keep[-h] == 2*(j//2)+f
                        assert up[-h] == j+(j%2 != f)
                        if h > overflow:
                            assert up[-h] < 2*K and up[-h]%2 == f
                        elif h == overflow:
                            top += 1
                            assert up[-h] == 2*K
                        ties += j%2 != f
                        rows += 1
    print("quantiles, overflow equalities, raw errors", rows, top, ties)


def local():
    count = sharp = 0
    for m in range(1, 12):
        for h, k in product(range(1,m+1), repeat=2):
            if k > h:
                continue
            for e in range(m+1):
                for delta in (e, 2*e):
                    if h-k < delta:
                        continue
                    plus,minus = e, delta-e
                    for u in range(m+1):
                        for v in range(max(0,u-minus),min(m,u+plus)+1):
                            # Current band exactness, earlier band always true.
                            assert ((u+plus >= h) or (u+plus >= k and v >= k)) == (v >= k)
                            count += 1
                            sharp += k == v and u+plus == h
    print("guard comparisons, boundary equalities", count, sharp)


def adversaries():
    up = keep = 0
    for m in range(2, 32):
        for e in range(1,(m-1)//2+1):
            for h in range(1,m+1):
                # Densest finite grid, in units of one atom. First choose
                # the smallest value that would pass on the earlier word.
                u = max(0,h-e)
                a = max(0,h-2*e)
                assert u <= m-e and a <= m-2*e
                first = [0]*(m-e-u)+[1]*e+[2]*u
                later = [1]*(m-u)+[3]*u
                yes = [1]*(m-2*e-a)+[2]*e+[3]*(e+a)
                no = [2]*(m-e-a)+[3]*e+[4]*a
                assert all(i <= j for i,j in zip(first,later))
                assert all(i <= j for i,j in zip(yes,no))
                assert first[-h] + (first[-h]%2) >= 2
                assert yes[-h]//2 == 1
                for k in range(1,h+1):
                    if h-k < e:
                        assert later[-k]+(later[-k]%2 != 1) < 2
                        up += 1
                    if h-k < 2*e:
                        assert no[-k]//2 == 1
                        keep += 1
    print("violations at insufficient shifts, upward and retained", up, keep)


def labels():
    count = 0
    for v in range(20,100):
        k = (v+1)//2
        l = (k-2)//4
        assert k+2*l <= v
        for bits in product(range(2),repeat=l):
            deg = [d for i,b in enumerate(bits) for d in (4*i+1+b,4*i+4-b)]
            assert max(deg) < k-1
            assert tuple(int(4*i+2 in deg) for i in range(l)) == bits
            assert sum(deg) == sum(8*i+5 for i in range(l))
            n = comb(v,2)
            if v >= 64:
                assert n <= 3*(comb(k,2)+sum(deg)) <= 2*n
            count += 1
    print("invariant label checks",count)


if __name__ == "__main__":
    checks()
    local()
    adversaries()
    labels()
