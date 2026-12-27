"""Check both endpoints and the resources for the two certificate forms."""
from itertools import product


def sizes(k, q):
    ball = sum(k**j for j in range(q+2))
    large = ball+k+2
    return ball, large, 2*k*ball+5


def onset(q):
    k = 3*(q+2)
    while 2**(k-1) < sizes(k, q)[2]:
        k += 1
    return k


def boundaries():
    count = 0
    for q in range(26):
        start = onset(q)
        for k in range(start, start+100):
            b, large, need = sizes(k, q)
            lo, hi = 2**(k-1), 2**k-1
            assert b >= k+1 and large <= 2*b+1
            assert sizes(k+1, q)[2] <= 2*need and need <= lo
            assert (lo-1).bit_length() == k-1 and (hi+1).bit_length() == k+1
            for n in (lo, lo+1, (lo+hi)//2, hi-1, hi):
                assert n.bit_length() == k
                for live in (k, large-1):
                    isolates = n-live
                    assert isolates >= max(3, k)
                    # Every possible sign distribution on the live part
                    # has the same threshold test, with either isolated sign.
                    for other in (0, k-1, k, live):
                        assert (min(other, live-other+isolates) >= k) == (other >= k)
                for copies, isolates in [(2, i) for i in range(4)]+[(1, k)]:
                    assert n-isolates >= large
                    for amount in (2, b):
                        rest = n-k*copies*amount-isolates
                        edges, path = (rest-3*(rest % 2))//2, rest % 2
                        assert edges >= 0 and 2*edges+3*path == rest
                count += 1
    print("onsets at ranks 0 through 8", [onset(q) for q in range(9)])
    print("block endpoint and interior rows", count)


def small():
    # theta tests whether the distinguished point is isolated.
    # Require at least k isolates and k live points on one graph.
    for n in range(1, 1025):
        k = n.bit_length()
        ok = n >= 2*k and k >= 2
        if ok:
            # One path on k vertices and all other vertices isolated.
            degree = [1]+[2]*(k-2)+[1]+[0]*(n-k)
            assert max(degree) <= k and min(degree.count(0), k) >= k
        else:
            assert n < 2*k
    assert (4).bit_length() == (6).bit_length() == 3
    assert 4 < 2*3 <= 6
    # The isolate count has to be weighted before comparing it to k.
    for k, extra in product(range(4, 60), (0, 1)):
        n = 2**(k-1)+extra
        assert n-k >= k > min(3, n-k)
    print("early isolate cases, weighted failures", 1024, 112)


if __name__ == "__main__":
    boundaries()
    small()
