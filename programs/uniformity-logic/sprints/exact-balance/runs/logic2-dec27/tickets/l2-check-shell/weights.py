"""Structural controls on sizes, intervals and weights. No path evaluation."""

from bisect import bisect_right
from fractions import Fraction


def size(j, c, d):
    return 2*c*(2*j+4+(j+2)**d)**2


def unary(i):
    return '1'*i+'0'


def header(k):
    # Valid zero-row header of exactly k bits. Third field is alphabet size.
    assert k >= 9
    e = unary(1)+unary(1)+unary(k-6)+unary(0)
    assert len(e) == k and '0' in e
    return e


def frame(e):
    return unary(len(e))+e


def windows(ell, k, c, d):
    D = 1 << (ell-2*k-1)
    A = int('1'+frame(header(k)), 2)*D
    Q = D*(1 << ((2*d-1)*ell))//4
    assert D >= 4 and A+2*D <= 2 << ell
    return A, D, Q, [size(i, c, d) for i in (A, A+D)]


def direct():
    # Supply a framed subset in each bin and a constant prior count.
    # Check both ends of each purportedly empty window. Gaps are huge.
    tests = cuts = impaired = 0
    for c, d in [(1, 1), (3, 2), (1, 3), (7, 7)]:
        for k in (9, 10, 20):
            for width in range(2, 12):
                ell = 2*k+1+width
                A, D, Q, (lo, hi) = windows(ell, k, c, d)
                assert lo+Q <= hi and hi+Q <= size(A+2*D, c, d)
                slots = [int(unary(r)+format(x, '0%db' % r)+'1'*(width-2*r-1), 2)
                         for r in range(1, (width-1)//2+1) for x in range(1 << r)]
                slots.append((1 << (width-1))-1)  # empty word
                assert min(slots) >= D//4 and len(set(slots)) == len(slots)
                events = sorted(size(A+t, c, d) for t in slots)
                nearby = sorted(events + [size(A+D+t, c, d) for t in slots])
                for t in (0, Q//2, Q-1):
                    diff = bisect_right(nearby, hi+t)-bisect_right(nearby, lo+t)
                    assert diff == len(events)
                    tests += 1
                # A single spike of height Q on the last endpoint changes
                # the exact mean by one. Counting only that endpoint fails.
                assert Fraction((Q-1)*diff+(diff+Q), Q) == diff+1
                assert diff+Q != diff+1
                impaired += 1
                # At each cut below or just above the placement, compare the
                # integrated discrepancy with the count of delayed positions.
                for X in (lo, events[0]+1, events[-1], hi-1, hi, hi+1):
                    stops = sorted({lo, *(n for n in events if n < X), X})
                    area = sum((b-a)*bisect_right(events, a)
                               for a, b in zip(stops, stops[1:]))
                    delayed = len(events)*max(X-hi, 0)
                    assert area-delayed == sum(max(min(X, hi)-n, 0) for n in events)
                    cuts += 1
    print("endpoint pairs", tests, "spikes", impaired, "partial horizon cuts", cuts)


def inverse_label(x, ell, c, d):
    lo, hi = 1 << ell, 2 << ell
    assert size(lo, c, d) <= x < size(hi, c, d)
    while lo+1 < hi:
        mid = (lo+hi)//2
        if size(mid, c, d) <= x:
            lo = mid
        else:
            hi = mid
    return bin(lo)[3:].index('0')


def collisions():
    labels = panels = maximum = 0
    for c, d in [(1, 1), (5, 3), (3, 7)]:
        for base in (16, 32, 64, 128):
            for ell in (4*base+34, 4*base+35):
                intervals = []
                owners = set()
                for r in range(base, 2*base):
                    a = ((r+1)**5).bit_length()-1
                    a //= 4
                    field = ell-2*r-a-5-2
                    if field % 2:
                        continue
                    k = field//2
                    assert k not in owners
                    owners.add(k)
                    _, _, Q, endpoints = windows(ell, k, c, d)
                    for lo in endpoints:
                        for x in (lo, lo+Q-1):
                            assert inverse_label(x, ell, c, d) == k
                            labels += 1
                        intervals.append((lo, lo+Q))
                intervals.sort()
                assert all(b <= c0 for (_, b), (c0, _) in zip(intervals, intervals[1:]))
                panels += bool(owners)
                maximum = max(maximum, len(owners))
    print("decoded endpoints", labels, "populated horizons", panels, "max lengths", maximum)


def weights():
    terms = tight = next_shell = overflow = 0
    widest = 0
    for n in range(6, 12):
        M = 1 << n
        for r in range(M//8, M):
            B = 1 << (r.bit_length()-1)
            L = 4*(r+1)
            assert L == 8*B if r == 2*B-1 else 4*B < L < 8*B
            next_shell += L == 8*B
            for k in (9, 10, 17, 29, 63):
                a0 = (M//(k+1)).bit_length()
                assert (k+1)*(1 << a0) > M
                assert a0 == 0 or (k+1)*(1 << (a0-1)) <= M
                total = count = 0
                for a in range(2*n+6):
                    ell = 2*r+2*k+a+2
                    if not M <= ell < 2*M:
                        continue
                    if (k+1)*(1 << a) <= ell:
                        # Negative control: square of first proposed cap
                        # need not dominate a term below the cutoff.
                        overflow += ell > 4*(k+1)*(1 << a)
                        continue
                    assert a >= a0
                    # Square both sides after cancelling 2^(-2k).
                    t = (a-a0)//2
                    assert ell*(1 << (2*t)) <= (k+1)*(1 << (a+2))
                    total += Fraction(1, 1 << t)
                    tight += a == a0
                    terms += 1
                    count += 1
                assert total <= 4
                widest = max(widest, count)
    assert overflow and tight and next_shell
    print("charges", terms, "initial", tight, "seams", next_shell,
          "max bands", widest, "uncut failures", overflow)


if __name__ == '__main__':
    direct()
    collisions()
    weights()
