"""Integer controls for the description, delay and normalized losses.

Synthetic column lengths and event times only. No machine table is run.
"""

from itertools import product

B = 10              # One fixed example of a slowdown exponent
D = 1 << B


def columns():
    checks = 0
    for width in range(1, 18):
        # All binary strings of length < width, including the empty column.
        n = (1 << width) - 1
        k = sum(j << j for j in range(width))
        for bits in range(1, 257):
            assert (n+1)*bits <= 4*k + ((1 << (bits//4+1))+1)*bits
            checks += 1
    # One literal read-blank, write-blank, stay row on t+1 tapes including
    # input, with two states and three symbols. The t work columns coincide.
    t = 1 << 16
    k = 3+(t+2)+4+2+1+2+4*(t+1)
    L = (t+1).bit_length()       # take a=t
    assert (t+1)*L > 3*k and 2*L <= k
    return checks


def charge(p, t):
    n, m = divmod(p, D-1)
    cost = p+t if t <= n else p+n+(D-m)+D*(t-n-1)
    assert cost == max(p+t, D*t)
    return cost


def timings():
    checked = last = 0
    for a, r in product(range(19), (0, 1, 2, 4, 9, 31, 63)):
        H = 1 << a
        target = D*H
        digit_work = (a+1)*((a+1).bit_length()+1)
        doubles = sum((1 << j)+1 for j in range(a))
        # An illustrative overhead and extremes of the whole allowed range.
        sample = digit_work+doubles+1
        assert sample <= target//4
        for extra in (0, 1, sample, target//4-1, target//4):
            P, Q = target//2+extra, 3*target//2+extra
            assert charge(P, H) == target < charge(P, H+1)
            assert charge(Q, 0) > target
            assert P+D*H > target and charge(P, H)+1 > target
            n = 2*r+a+B
            for j in range(n//2+1):
                budget = 1 << (n-2*j)
                breakpoints = [0, H, budget//D, budget-P, budget-Q,
                               P//(D-1), Q//(D-1)]
                for t in {x+d for x in breakpoints for d in (-1, 0, 1)
                          if x+d >= 0}:
                    left = charge(P, t) <= budget
                    right = charge(Q, t) <= budget
                    if j < r:
                        assert left == right == (t <= H << (2*(r-j)))
                        last += (t == budget//D)
                    elif j == r:
                        assert left == (t <= H) and not right
                    else:
                        assert not left and not right
                    checked += 1
    return checked, last


def bins():
    # Half the population (rounded up) gets two successes at 0. The rest
    # get the same late event twice. Count indicators, never multiplicities.
    def mock(k, ell, delay, late):
        n = ell-2*k-2
        return sum(((1 << j)+1)//2 * (charge(delay, 0) <= 1 << (n-2*j))
                   + ((1 << j)//2) * (charge(delay, late) <= 1 << (n-2*j))
                   for j in range(n//2+1))

    pairs = wrong = 0
    for a, r, off in product(range(13), range(20), (-1, 0, 1)):
        H = 1 << a
        t = H+off
        P, Q = D*H//2+1, 3*D*H//2+1
        ell = 2*41+2*r+a+B+2
        x = mock(41, ell, P, t)
        y = mock(44, ell+6, Q, t)
        expected = ((1 << r)+1)//2 + ((1 << r)//2)*(t <= H)
        assert x-y == expected
        wrong += x-mock(44, ell, Q, t) != expected
        pairs += 1
    assert wrong
    return pairs, wrong


def tails():
    # epsilon=1/2, ell=4*s^2. Then k cutoff is log_2 s, deadline cutoff s^3.
    cases = large = long = bulk = boundary = 0
    for s in range(2, 27):
        ell = 4*s*s
        for k in sorted(set(range(20)) | {s, ell//8, ell//2-1}):
            if 2*k+2 > ell:
                continue
            rem = ell-2*k-2
            residual = []
            for j in range(rem//2+1):
                H = 1 << (rem-2*j)
                if (k+1)*H > ell:
                    residual.append((j, H))
            total = sum(1 << j for j, _ in residual)
            assert (ell*total**2 << (2*k)) <= (k+1) << ell
            cases += 1
            if 1 << k >= s:
                assert s*ell*total**2 <= 1 << ell
                large += 1
                continue
            tail = sum(1 << j for j, H in residual if H > s**3)
            assert s*ell*tail**2 <= 4 << ell
            long += tail != 0
            for j, H in residual:
                if H <= s**3:
                    assert j+1 >= s*s
                    assert 1 << (2*k) <= j+1 and H**2 <= (j+1)**3
                    bulk += 1
                    boundary += H == s**3
    assert boundary and long and large and bulk
    return cases, large, long, bulk, boundary


if __name__ == "__main__":
    print("Column inequalities", columns())
    print("Timing comparisons and earlier last ticks", timings())
    print("Bin pairs and misalignment errors", bins())
    print("Bins, large k, long tails, covered terms, endpoint terms", tails())
