"""Finite pricing checks. No table execution or computation search."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb


Z = F(64, 125)


def grammar():
    assert Z**3*(1+Z+Z**2)/(1-Z)**2 < 1
    assert Z**3/(1-Z)**2 < 1
    assert (2*Z)**30 > 2
    # The next round number already misses the triple test.
    big = F(513, 1000)
    assert big**3*(1+big+big**2)/(1-big)**2 > 1
    for j in range(1, 4097):
        lo, hi = 0, j+1
        while hi-lo > 1:
            n = (hi+lo)//2
            if n**4 <= j**3:
                lo = n
            else:
                hi = n
        n = lo
        T, U = 15*n//16, 31*n//32
        assert 32*(T+2)+n <= 32*U+96
        assert 30*n < 32*(T+1)


def prod(a, b, cap):
    out = [0]*(cap+1)
    for i, x in enumerate(a[:cap+1]):
        if x:
            for j, y in enumerate(b[:cap+1-i]):
                out[i+j] += x*y
    return out


@lru_cache(None)
def power(size, repeats, cap):
    # [z^i] (1+...+z^(size-1))^repeats by inclusion-exclusion.
    if not repeats:
        return [1] + [0]*cap
    if not size:
        return [0]*(cap+1)
    return [sum((-1)**j * comb(repeats, j)
                * comb(i-j*size+repeats-1, repeats-1)
                for j in range(min(repeats, i//size)+1))
            for i in range(cap+1)]


def literals(limit):
    """Count ordered row spellings over all valid unary headers."""
    counts = [0]*(limit+1)
    for tapes in range(1, limit-7):
        for rows in range(limit):
            fixed = 4+tapes+rows*(3+3*tapes)
            cap = limit-fixed
            if cap < 4:
                break
            states, letters = [0]*(cap+1), [0]*(cap+1)
            for q in range(1, cap-2):
                x = prod(power(q-1, rows, cap-q), power(q, rows, cap-q), cap-q)
                for j, v in enumerate(x):
                    states[q+j] += v
            for a in range(3, cap):
                for j, v in enumerate(power(a, 2*tapes*rows, cap-a)):
                    letters[a+j] += v
            mass = prod(prod(states, letters, cap), power(3, tapes*rows, cap), cap)
            for i, v in enumerate(mass):
                counts[fixed+i] += v
    return counts


def prices():
    n = literals(64)
    # Through length 15 only zero-row headers fit. At 16 add one row
    # in the minimum two-state header and one tape with all zero fields.
    for k in range(9, 16):
        assert n[k] == comb(k-7, 2)
    assert n[16] == comb(9, 2)+1
    assert prod(power(3, 2, 6), [1, 1, 1], 6) == [
        sum(sum(xs) == j for xs in product(range(3), repeat=3)) for j in range(7)]
    moment = sum((k+1)*v*Z**k for k, v in enumerate(n))
    for T in range(81):
        price = sum(F(v*(k+1), 1 << max(k, T)) for k, v in enumerate(n))
        assert (2*Z)**T * price <= moment
    # The same moment cannot be used with the count of all bit strings.
    assert (2*Z)**64 > 1
    print("valid spellings through 64", sum(n), "adaptive budgets", 81)


def capacity():
    count = equality = late = 0
    for ell in range(1, 130):
        for k in range(1, (ell-2)//2+1):
            tail = []
            for r in range((ell-2*k-2)//2+1):
                H = 1 << (ell-2*k-2-2*r)
                if (k+1)*H == ell:
                    equality += 1
                if (k+1)*H > ell:
                    tail.append((r, H))
            for stride in (1, 2, 3):
                part = tail[::stride]
                if not part:
                    continue
                w = sum(1 << r for r, _ in part)
                least = part[-1][1]
                assert (w*w << (2*k))*least <= 1 << ell
                assert ell*(w*w << (2*k)) <= (k+1) << ell
                count += 1
                high = [(r,H) for r,H in part if H > 4*ell]
                if high:
                    mass = sum(1 << r for r, _ in high)
                    assert 4*ell*(mass*mass << (2*k)) <= 1 << ell
                    late += 1
    assert equality and late
    print("capacity subsets, inclusive cutoffs, late subsets", count, equality, late)


def size(j):
    return 2*(2*j+4+(j+2)**2)**2


def positions():
    # Input table with one state, one tape, alphabet of size three, no rows.
    unary = lambda i: "1"*i+"0"
    e = "".join(map(unary, (1, 1, 3, 0)))
    key = int("1"+unary(len(e))+e, 2)
    checks = clipped = 0
    for width in range(1, 18):
        D = 1 << width
        A = key*D
        J = 1 << (A.bit_length()-1)
        edge = size(A+D)
        for r in range((width-1)//2+1):
            a = width-1-2*r
            for w in range(1 << r):
                tail = unary(r)+(format(w, f"0{r}b") if r else "")+"1"*a
                j = A+int(tail, 2)
                assert (A+D-j)*(1 << r) <= D
                pos = size(j)
                assert (edge-pos)*(1 << r) <= 2000*J**3*D
                for X in (pos, pos+1, (pos+edge)//2, edge, edge+1):
                    lost = max(0, X-pos)-max(0, X-edge)
                    assert lost == min(edge, X)-min(pos, X) <= edge-pos
                    checks += 1
                    clipped += int(pos < X < edge)
    print("placement checks, horizon inside delay", checks, clipped)


if __name__ == "__main__":
    grammar()
    prices()
    capacity()
    positions()
