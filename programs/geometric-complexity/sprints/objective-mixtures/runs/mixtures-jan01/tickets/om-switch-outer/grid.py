"""Exact checks for the prefix version of the small-mass cover."""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def grid(freq, r, sign):
    k = 3*r
    C = 32*comb(k, 2)*(12*r+2)**2+2
    assert sum(freq) == r and len(freq) == k
    j = []
    for i, p in enumerate(freq):
        # Test both extrema of the error rectangle.
        err = F(sign*(-1)**i, C)
        y = k*(p+4*err)/(1-12*err)
        idx = min(k-1, max(0, int(y//1)-1))
        assert abs(k*p-y) < 1
        assert idx <= k*p <= idx + 3
        j.append(idx)
    assert sum(j) >= k*(r-3)
    return j


def cover(j, S):
    k, r = len(j), len(j)//3
    cap = min(k, 2*r+5)
    assert sum(j[i] for i in S) <= 2*k
    # Coefficients count threshold tuples inducing each retained size.
    dist = [1]
    for i, v in enumerate(j):
        nxt = [0]*(len(dist)+1)
        for size, count in enumerate(dist):
            if i not in S:
                nxt[size] += count*v
            nxt[size+1] += count*(k-v)
        dist = nxt
    assert sum(dist[:cap+1])*k**4 >= k**k
    assert sum(i*b for i, b in enumerate(dist)) <= (2*r+5)*sum(dist)
    return sum(dist[:cap+1]) < sum(dist)


def tests():
    checked = nontrivial = 0
    for r in [6, 8, 17, 32]:
        k = 3*r
        for i in range(k):
            assert (k-i)**(k-1)*k**i >= k**(k-1)
        for t in [F(0), F(1, 2), F(1), F(1, k**3)]:
            p = [(1-t)*int(i < r) + t/3 for i in range(k)]
            for sign in (-1, 1):
                j = grid(p, r, sign)
                for start in range(0, k, r):
                    S = set()
                    for h in range(k):
                        i = (start + h) % k
                        if sum(j[l] for l in S)+j[i] <= 2*k:
                            S.add(i)
                    nontrivial += cover(j, S)
                    checked += 1
    return checked, nontrivial


def rows(r):
    k = 3*r
    masks = list(combinations(range(k), r))
    laws = [[1]*len(masks), list(map(sum, masks)), [1]+[0]*(len(masks)-1)]
    counts = [0, 0]
    for w in laws:
        mass = sum(w)
        p = [sum(b for b, a in zip(w, masks) if i in a) for i in range(k)]
        j = grid([F(a, mass) for a in p], r, 1)
        pair = {(i, l): sum(b for b, a in zip(w, masks) if i in a and l in a)
                for i, l in combinations(range(k), 2)}
        loss = {}
        for size in range(k+1):
            for S in combinations(range(k), size):
                total = sum(p[i] for i in S)
                f = mass-total+sum(pair[t] for t in combinations(S, 2))
                assert f >= 0
                if total <= 2*mass:
                    assert sum(j[i] for i in S) <= 2*k
                else:
                    assert size >= 3
                delsum = sum(loss[U] for U in combinations(S, size-1)) if size else 0
                assert delsum == (size-2)*f+2*mass-total
                loss[S] = f
                counts[int(total > 2*mass)] += 1
    return counts


if __name__ == "__main__":
    print("cover fixtures, with overflow", tests())
    print("small, large", rows(3), rows(4))
