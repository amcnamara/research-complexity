"""Two placement sizes, shifted labels, and optional unread-bit controls."""
from fractions import Fraction as F
from itertools import product
from math import comb


def capacity():
    checks = 0
    for v in range(12, 601):
        t = (v+1)//2
        for V in range(16*v, 16*v+4):
            # Only test the capacity inequalities at toy orders.
            # The asymptotic failure bounds use much larger V.
            N, b, k = comb(V, 2), V//4, (V+1)//2-t
            assert b >= 2*v and b+k <= V
            forced = comb(k, 2)+b*k
            assert N <= 3*forced <= 3*(forced+comb(b, 2)) <= 2*N
            for s in (v, 2*v):
                assert s//5+s//32 < t
                assert k + t == (V+1)//2
                checks += 1
        # At size v the expected count is below even the forced clique.
        assert F(3, 16)*comb(v, 2) < comb(t, 2)
        # At size 2v the whole density range is safely between the
        # required clique and the bipartite capacity, with rounding.
        assert comb(t, 2) <= F(1, 10)*comb(2*v, 2)
        assert F(2, 5)*comb(2*v, 2) <= v*v
    return checks


def offsets():
    checked = 0
    for v in range(12, 201):
        t, m = (v+1)//2, comb(2*v, 2)
        for D in sorted({1, 2, v.bit_length(), v.bit_length()**2}):
            for k in ((m+7)//8, m//4):
                assert comb(t, 2) <= k <= k+D+2 <= v*v
                assert 8*min(k, m-k-D-2) >= m
                for before, after in product((0, 1), repeat=2):
                    # Exterior contributions to the three weights cancel.
                    provisional = k-before+after+D+1
                    assert k+D <= provisional <= k+D+2
                    checked += 1
    return checked


# Independent checks for a possible product-path argument.
# The two-weight proof uses neither control below.
def leaf():
    # Positive response with an ordered D-weight clip and raw positions.
    cases = positive = 0
    for s in range(2, 10):
        for D, start, other in product(range(1, 4), range(s+1), (0, s//2, s)):
            U, V = ([0]*(s+1) for _ in range(2))
            for word in range(1 << s):
                j = word.bit_count()
                for counts, lag in ((U, D), (V, 0)):
                    val = ((word & 1) and j >= start+lag) or (
                        (word & 2) and j >= other+lag)
                    counts[j] += int(bool(val))
            u = [F(x, comb(s, j)) for j, x in enumerate(U)]
            v = [F(x, comb(s, j)) for j, x in enumerate(V)]
            assert u == sorted(u) and all(x <= y for x, y in zip(u, v))
            assert all(v[j] <= u[j+D] for j in range(s-D+1))
            for p in (F(5, 32), F(11, 64), F(3, 16)):
                pi = [comb(s, j)*p**j*(1-p)**(s-j) for j in range(s+1)]
                unread = sum(a*(j-s*p)*u[j] for j, a in enumerate(pi))
                increments = sum(pi[j]*(s-j)*(u[j+1]-u[j]) for j in range(s))
                assert unread == p*increments and unread >= 0
                hit = sum(pi[j]*(v[j]-u[j]) for j in range(s+1))
                positive += int(hit > 0)
                cases += 1
    return cases, positive


def shifts():
    checked = 0
    for s in (10**9, 10**11, 10**13):
        # Round the width s^(2/3) outward by integer comparison.
        h = int(s**(2/3))
        while h**3 < s*s:
            h += 1
        for p in (F(5, 32), F(11, 64), F(3, 16)):
            j = int(s*p)+h
            ratio = F(1)
            for i in range(1, 65):
                ratio *= F(j+i, s-j-i+1)*(1-p)/p
                # This is the largest ratio for any start in the window.
                assert ratio <= 2 and 2*(j+i) <= s
                checked += 1
    return checked


if __name__ == '__main__':
    print("placement capacities", capacity())
    print("paired offsets", offsets())
    print("leaf identities, positive gaps", *leaf())
    print("shifted mass comparisons", shifts())
