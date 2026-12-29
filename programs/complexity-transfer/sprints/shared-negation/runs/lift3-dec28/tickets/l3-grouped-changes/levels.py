"""Fixed-depth timing, loss and price tests. No circuit or instance search."""
from itertools import product
from schedule import cover


def slots():
    trials = 0
    for v, s in ((2, 8), (3, 8), (4, 8), (5, 8), (5, 16)):
        n = s**(v+1)
        N = 16*s**v * ((n+176*s**v-1)//(16*s**v))
        # Include the empty prefix, last prefix, and just either side of
        # aligned group boundaries. The lower support edge can be clipped.
        ranks = {0, n, 1, n-1, n//2, n//2-1, n//2+1}
        for j in range(v+1):
            for off in (-1, 0, 1):
                for t in (1, 31, 32, 33, 64):
                    ranks.add(min(n, t*s**j+off))
        for r in ranks:
            for i in range(1, v+1):
                R = s**i
                # The scan gathers before using any of the new rows.
                out = cover(r-64*R, r+64*R, R, N)
                assert len(out) <= 129 and out.stop*R <= N
                if i < v:
                    for upper in (0, 1, R, R*s):
                        avail = cover(r-64*R, r+64*R+upper, R, N)
                        assert out.start == avail.start and out.stop <= avail.stop
                low, high = out.start*R, out.stop*R
                if i == 1:
                    assert low <= max(0, r-32*s) and r+33*s <= high
                else:
                    L = R//s
                    first = cover(r-32*R, r+33*R, L, N)
                    second = cover(r-64*L, r+64*L+R, L, N)
                    assert low <= first.start*L and first.stop*L <= high
                    assert low <= max(0, second.start*L-24*R)
                    assert second.stop*L + 24*R <= high
                    for a, b in ((-32*R, 32*R), (-64*L, 64*L)):
                        for rem in sorted({1, L, L+1, R-1, R}):
                            before = cover(r+a, r+b+rem, L, N)
                            for step in (0, 1):
                                after = cover(r+a+step, r+b+rem-1+step, L, N)
                                assert 0 <= after.start - before.start <= 1
                                assert after.stop <= before.stop
                trials += 1
    print("nested band tests", trials)


def prefix_hits():
    checks = worst = naive = 0
    # Each vote has at most one deleted child at any live prefix.
    # At a given leaf, a different level can explain each lost vote.
    for v in (2, 3, 4):
        for shift in range(6):
            p, K = 11, 4*v
            for word in product(range(p), repeat=v):
                hits = [0]*v
                total = 0
                for t in range(K):
                    for j, digit in enumerate(word):
                        forbidden = (t-3*j+shift*(1+sum(word[:j]))) % p
                        if digit == forbidden:
                            hits[j] += 1
                            total += 1
                            break
                if K <= 4*total:
                    assert K <= 4*v*max(hits)
                    worst = max(worst, len([x for x in hits if x]))
                    naive += K > 4*max(hits)
                checks += 1
    assert worst == 4 and naive
    print("prefix paths", checks, "all levels hit", worst, "missed without depth", naive)


def budgets():
    checked = 0
    for v in range(2, 19):
        for h in (512, 1024, 2048):
            s = 1 << h
            p = s << 64
            H = h+64
            A = 100*(v+1)
            a = s//(10**6*A**(v+1)*(H+1))
            b = a*s//(10**4*4**(v+1)*p*(H+1))
            assert b > 0
            B = m = 0
            K = ((8*p+b-1)//b) | 1
            assert 8*p <= K*b
            for j in range(v, 0, -1):
                assert B+b < 4**(v+1)*b
                assert (B+b)*s+4*(B+4*b)*(H+1)*p <= a*s
                assert m + 2*a <= 2*a*A**(v-j)
                M = 32*(v+1)*(m+2*a)
                assert 4*(j-1)*(m+2*a) <= M
                assert 8*v*(m+a+H*(M+a)) <= s
                B, m = 2*(B+b), M
                checked += 1
            assert 8*v*(H+2)*(m+2*a) <= s
    print("recursive budgets", checked)


def prices():
    # Check exponents with variable traveler width w=s^b. Constant factors
    # and logarithms are omitted. Count both sends and suffix gatherings.
    tested = 0
    for i in range(1, 20):
        for b in range(21):
            gather = 1+2*i+b
            edge = 2*i+max(0, b-1)
            outbound = 1 + 2*i + b
            suffix = 1+1+2*(i-1)+b+1
            assert max(outbound, suffix) <= gather
            if i > 1:
                prep = 1+2*(i-1)+1
                link = 1+max(1+2*(i-1), i+i-1, 1+2*(i-1)+max(0, b-1))
                assert max(prep, link) == edge
            assert (i-1)+i+max(1,b) == edge
            tested += 1
    print("price recurrences", tested)


if __name__ == "__main__":
    slots()
    prefix_hits()
    budgets()
    prices()
