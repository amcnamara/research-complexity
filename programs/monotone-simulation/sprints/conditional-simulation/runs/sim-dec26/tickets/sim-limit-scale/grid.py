"""Variable caps, exact grid costs and directed integer bounds on both gains."""
from functools import cache
from math import comb, isqrt, prod
from pathlib import Path
import importlib.util

parent = Path(__file__).resolve().parents[1] / "sim-limit-depth" / "depth.py"
spec = importlib.util.spec_from_file_location("fixed", parent)
fixed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixed)
H, power = fixed.H, fixed.power


def params(N, A, h, q):
    # Integer A here. The size theorem allows arbitrary fixed real A.
    ell = N.bit_length()-1
    if q == 0:
        return 0, 0, 0
    cap = min(q, ell//2)
    g = max(1, ((N**A).bit_length()-1)//(16*h))
    s = min(cap-1, (g**(h-1)).bit_length()-1)
    k = 1
    while (k+1)**(h-1) <= (1 << s):
        k += 1
    assert 1 <= k <= g and k**(h-1) <= 1 << s < (k+1)**(h-1)
    return s, cap-s, k


@cache
def fanins(h, k):
    if k == 1:
        return (1,)
    seq = [k]
    lo = hi = H >> k
    for i in range(2, h+1):
        numerator = k*H if i < h else H
        assert lo > 0 and numerator//hi == numerator//lo
        s = numerator//hi
        seq.append(s)
        if i < h:
            lo, hi = power(H-hi, s), power(H-lo, s, True)
    assert prod(seq) <= 1 << (3*h*k)
    return tuple(seq)


@cache
def tails(h, k, s, N, W, j):
    # Bias at the sampled leaf. h odd starts with OR, h even with AND.
    cells = max(2, 1 << s)
    assert 0 <= W <= N and 1 <= j < cells
    num = (N+W)*cells-j*N
    den = 2*N*cells
    lo, hi = H*num//den, (H*num+den-1)//den
    if k == 1:
        return lo, hi
    for i, size in enumerate(fanins(h, k)):
        if (h-i) % 2:
            lo, hi = H-power(H-lo, size, True), H-power(H-hi, size)
        else:
            lo, hi = power(lo, size), power(hi, size, True)
    assert 0 <= lo <= hi <= H
    return lo, hi


def law(N, W, D, h, k, s, u):
    cells = max(2, 1 << s)
    j = (2*cells*W+N)//(2*N)
    p = tails(h, k, s, N, W, j)
    if s == 0:
        assert j == 1
        mass = H
    else:
        prev = H if j == 1 else tails(h, k, s, N, W, j-1)[0]
        mass = prev-p[1]
    assert mass > 0
    real = fixed.lower_mass(u, p)
    left = fixed.lower_mass(u, tails(h, k, s, N, W-D, j))
    right = fixed.lower_mass(u, tails(h, k, s, N, W+D, j))
    for gain in (fixed.lower_win(real, left), fixed.lower_win(right, real)):
        assert gain > 0
        # A conservative scale check only at these finite test points.
        assert (10**7*N*mass*gain)**2 >= H**4*(D*(1 << s))**2*u
    return 2


def sweep():
    gains = 0
    counts = [0]*3
    depths = set()
    for h in range(3, 9):
        for e in (16, 48, 92, 144):
            N = comb(isqrt(2 << e)+2, 2)
            assert N.bit_length()-1 == e
            for A in (4, 16, 32):
                b = ((A*e)**(h-1)).bit_length()-1
                g = max(1, ((N**A).bit_length()-1)//(16*h))
                a = (g**(h-1)).bit_length()-1
                for q in sorted({0, 1, 2, a, a+1, a+2, b, b+1, b+2, e, 2*e}):
                    s, u, k = params(N, A, h, q)
                    if not q:
                        assert (s, u, k) == (0, 0, 0)
                        counts[0] += 1
                        continue
                    counts[1 if u == 1 else 2] += 1
                    if k > 1:
                        depths.add(h)
                    for W in ((N+2)//3, N//2, 2*N//3):
                        for D in (1, e):
                            gains += law(N, W, D, h, k, s, u)
    assert len(depths) == 6 and min(counts) > 0
    print("zero cap, one fresh, multiple fresh", *counts)
    print("two-sided gains", gains, "depths", sorted(depths))


def rates():
    tested = 0
    # Use floor(log N) to compute an exact integer comparison scale.
    for h in range(3, 11):
        for e in (384, 640):
            N = comb(isqrt(2 << e)+2, 2)
            for A in (2, 8, 32):
                M = (A*e)**(h-1)
                b = M.bit_length()-1
                assert 3*e//8 >= b
                g = max(1, ((N**A).bit_length()-1)//(16*h))
                a = (g**(h-1)).bit_length()-1
                for q in range(1, 2*e+1):
                    # Same s,u as in params. Verify the gap at every cap.
                    s = min(q-1, e//2-1, a)
                    u = min(q, e//2)-s
                    bill = ((1 << min(q, b))-1)**2+M*M*max(0, q-b)
                    achieved = (1 << (2*s))*u
                    assert bill <= 64*(32*h)**(2*(h-1))*achieved
                    assert achieved <= (b-a+2)*bill
                    tested += 1
    print("cap comparisons", tested)


if __name__ == "__main__":
    rates()
    sweep()
