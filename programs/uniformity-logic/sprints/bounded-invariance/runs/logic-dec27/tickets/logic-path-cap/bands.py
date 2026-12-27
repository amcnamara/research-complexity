"""Arithmetic controls for a single active graph inside the capped graph."""
from math import isqrt


def passes(n, w, b):
    return n > 0 and w+1 <= n and w <= isqrt(n) and n.bit_length() <= min(b, n-b)


def band(t):
    w = (1 << t)-1
    return w*w, (w+1)**2-1


def around(t):
    w = (1 << t)-1
    lo, hi = band(t)
    if t <= 9:
        return range(0, hi+4)
    return sorted({p+i for p in (1 << (2*t-1), lo, hi+1, (w+2)**2, 1 << (2*t+1))
                   for i in (-2, -1, 0, 1, 2)})


def controls():
    checked = successes = 0
    for t in range(3, 129):
        w, b = (1 << t)-1, 2*t
        lo, hi = band(t)
        assert lo <= hi < hi+1 < band(t+1)[0]
        assert hi-lo+1 == 2*w+1
        for n in around(t):
            ok = passes(n, w, b)
            assert ok == (lo <= n <= hi)
            if ok:
                assert n.bit_length() == b and isqrt(n) == w
                assert n-(w+1) >= 0 and b*b < n
                successes += 1
            assert not passes(n, w+1, b)     # one surplus active point
            assert not passes(n, w, b-1)     # missing just one vote
            assert not passes(n, w, b-2)     # one row failed, full layout
            checked += 1
        # The degree cutoff in the fixed-degree proof never fires here.
        for n in (lo-1, lo, hi, hi+1):
            D = isqrt(n)
            assert n < 2*(1+D+D*D)*n.bit_length()+5
    print("size checks, inside", checked, successes)
    for t in (8, 9, 10, 11):
        print("t, w, votes, inclusive endpoints", t, (1 << t)-1, 2*t, *band(t))


if __name__ == "__main__":
    controls()
