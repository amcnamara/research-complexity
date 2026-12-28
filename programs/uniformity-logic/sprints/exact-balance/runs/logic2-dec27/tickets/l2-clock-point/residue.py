"""Check identities on synthetic counts, sparse error arrays and one waiting table.
No interpreter, solver or path search. All deadline comparisons use integers.
"""
from bisect import bisect_right
from fractions import Fraction
from itertools import product
from math import isqrt


def mix(count, r, f, K, ell, cost):
    # Positions satisfying the actual table frame and the first zero bit.
    total = 0
    for n in range(1, (ell-2*K-2)//2+1):
        if n % (f+1) != (r+1) % (f+1):
            continue
        budget = 1 << (ell-2*K-2-2*n)
        if cost <= budget:
            total += count(n-1)
    return total


def shifts():
    tested = shifted = late = lost = 0
    for r, f, K in product(range(40), range(2, 12), (19, 23, 42)):
        ell = 2*K+2*(r+1)+f+2
        M = f+1
        for H in (1, 2, 4, 8, 16, 32):
            # Supplied counts for time zero, waiting, last tick, one tick
            # too late, and one accepted word per length.
            for mode in range(5):
                def count(j):
                    steps = (0, j+1, H, H+1, H-1)[mode]
                    return (1 if mode == 4 else 1 << j) if steps <= H else 0
                B = 1 << f
                for cost in (B//4, B):
                    def obs(offset, actual=K):
                        return mix(count, r, f, actual, ell-offset, cost)
                    truth = sum(count(j) for j in range(r, -1, -M))
                    assert obs(0) == truth
                    assert 0 <= (truth-count(r))*B < 1 << r
                    tested += 1
                    if r >= M:
                        assert obs(0)-obs(2*M) == count(r)
                        shifted += 1
                    if cost == B//4 and count(r):
                        # A fast target still appears in the next shorter band.
                        assert obs(0)-obs(2) == 0
                        lost += 1
                    if cost == B and count(r):
                        # A one-bit alphabet padding changes the physical time.
                        assert obs(0, K+1) == truth-count(r)
                        assert obs(-2, K+1) == truth
                        late += 1
    print("mixed checks, exact subtractions, wrong shifts, width misses",
          tested, shifted, lost, late)


def unary(i):
    return "1"*i+"0"


def code(*fields):
    return "".join(map(unary, fields))


def size(i):
    # c=d=1, p=2
    return 18*(i+2)**2


def bin_start(e, width):
    return int("1"+unary(len(e))+e, 2) << width


def tail_value(word, r, a):
    chunk = (((1 << r)-1) << (r+1)) | word
    return ((chunk+1) << a)-1


def valid_tail(v, width):
    s = format(v, f"0{width}b")
    r = s.find("0")
    return 0 <= r and 2*r+1 <= width and "0" not in s[2*r+1:]


def windows():
    # Actual positions for a time-zero table with unused symbol padding.
    bins = spikes = quarters = 0
    for pad, width in product((0, 1, 4), range(2, 14)):
        e = code(1, 1, 3+pad, 0)
        K = len(e)
        ell = 2*K+1+width
        J = 1 << ell
        A, D = bin_start(e, width), 1 << width
        Q, h = D*J//4, 2*ell+9
        X = 1 << h
        x, y = size(A), size(A+D)
        assert A+2*D <= 2*J and size(2*J) < X
        assert x+Q <= size(A+D//4) < y
        assert y+Q <= size(A+D+D//4) < X
        assert X == Q << (9+2*K+3)
        jumps = [size(A+t) for t in range(D) if valid_tail(t, width)]
        assert len(jumps) == sum(1 << j for j in range((width+1)//2))
        assert not any(valid_tail(t, width) for t in range(D//4))
        quarters += D//4
        # Add outside jumps on both sides as possible prefix offsets.
        jumps = [size(A-1)] + jumps + [size(A+D+D//4)]
        for w in (0, Q//2, Q-1):
            assert bisect_right(jumps, y+w)-bisect_right(jumps, x+w) == len(jumps)-2
        bins += 1
        for site, amount in product((x, x+Q-1, y, y+Q-1), (3, -2)):
            # A single wrong endpoint saturates the full absolute-error bound.
            # The immediately adjacent horizon can have no error at all.
            def delta(horizon, lo):
                return amount if horizon == h and lo <= site < lo+Q else 0
            assert delta(h+1, y) == delta(h+1, x) == 0
            err = Fraction(delta(h, y)-delta(h, x), Q)
            assert abs(err) == Fraction(abs(amount), X)*(1 << (9+2*K+3))
            spikes += 1
    print("bins, invalid first-quarter tails, sharp spikes", bins, quarters, spikes)


# Advance on either input letter, then accept on the first blank.
WAIT = code(2, 1, 3, 3, 0, 0, 1, 1, 2, 0, 0, 2, 2, 2, 0, 1, 0, 0, 1)


def waiting_area(h, inspect=False):
    # Sum C(t) over [0,2^h) for the restriction to WAIT, by arithmetic
    # progressions of indices shortened at the last visible index.
    X = 1 << h
    cap = isqrt((X-1)//18)-2
    area = 0
    for width in range(1, h):
        A = bin_start(WAIT, width)
        if A > cap:
            break
        for r in range((width+1)//2):
            a = width-2*r-1
            stride = 1 << a
            if stride < r+1:
                continue
            first = A+tail_value(0, r, a)
            cnt = min(1 << r, max(0, (cap-first)//stride+1))
            s1 = cnt*(cnt-1)//2
            s2 = cnt*(cnt-1)*(2*cnt-1)//6
            squares = cnt*(first+2)**2+2*(first+2)*stride*s1+stride**2*s2
            value = cnt*X-18*squares
            if inspect:
                def directly(w):
                    digits = format(w, f"0{r}b") if r else ""
                    off = int(unary(r)+digits+"1"*a, 2)
                    return max(0, X-size(A+off))
                assert value == sum(map(directly, range(1 << r)))
            area += value
    return area


def waiting():
    # Compare with listed words in short visible tails. For larger spikes
    # compare the squared normalized mass with loose constant brackets.
    start = 4*len(WAIT)+6
    for h in range(start, start+46):
        waiting_area(h, inspect=True)
    for i in range(8, 12):
        h = 1 << i
        X = 1 << h
        area = waiting_area(h)
        z2 = Fraction(h*area**2, X**2 << (h//2))
        assert Fraction(1, 1 << (2*len(WAIT)+20)) < z2 < 1
    print("waiting width, direct comparisons, spike exponents",
          len(WAIT), 46, [1 << i for i in range(8, 12)])


if __name__ == "__main__":
    shifts()
    windows()
    waiting()
