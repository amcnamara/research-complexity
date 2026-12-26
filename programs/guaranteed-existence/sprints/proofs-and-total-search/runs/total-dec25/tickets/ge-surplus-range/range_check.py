"""Compare direct atom sums to the two surviving levels and the biased boxes."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, prod
from pathlib import Path
from runpy import run_path

parent = Path(__file__).resolve().parents[1] / "ge-surplus"
numerator = run_path(str(parent / "check.py"))["numerator"]
expand = run_path(str(parent / "upper.py"))["expand"]


def ledger(n, d):
    m, N, t = n+d, n+d-2, d-1
    R = m + n*comb(m, 2) + m*comb(n, 2)
    I = sum(F(comb(n, k), d*comb(d+k, k)) for k in range(n+1))
    tail = F(sum(comb(m, k) for k in range(n+1)), 2**m)
    base = F(comb(N, t), n*n*2**N)
    assert base*R*I == F(4*R, n*m*(m-1))*tail
    return R*I, base


def levels(masks, n, perms):
    """Return n! n^m times the box mass with the first two rows at hole zero."""
    N = len(masks)
    a = [h.bit_count() for h in masks]
    g = [[n*((h >> j) & 1) - b for j in range(n)] for h, b in zip(masks, a)]
    total = 0
    for size in (n-1, n):
        for chosen in combinations(range(N), size):
            omit = prod(a[i] for i in range(N) if i not in chosen)
            if not omit:
                continue
            total += omit * sum(
                prod(g[i][j] for i, j in zip(chosen, perm))
                * (1 if size == n else 2*n*(perm[-1] == 0)-1)
                for perm in perms)
    return total


def biased(n, d, k):
    """Mass normalized by base for a common k-set containing 0 and its complement."""
    t = d-1
    p = F(k, n)
    D = (1-p)**k * (-p)**(n-k)
    Q = D / (p*(1-p))
    c = Q * 2**(n-1)
    return (c*(2*p)**t*(1+F(t, n)*(1-p)),
            (-1)**(n-1)*c*(2*(1-p))**t*(1-F(t, n)*p))


def check(n, d):
    R_I, base = ledger(n, d)
    m, N = n+d, n+d-2
    scale = factorial(n)*n**m
    holes = range(n)
    weights = {w: numerator(w, n) for w in product(holes, repeat=m)}
    assert sum(weights.values()) == scale
    for w in product(holes, repeat=m-1):
        target = n*numerator(w, n) if d > 1 else n**m * (len(set(w)) == n)
        assert sum(weights[w + (j,)] for j in holes) == target

    sets = [tuple(j for j in holes if h >> j & 1) for h in range(2**n)]
    perms = list(permutations(holes))
    full = 2**n-1
    peak = count = 0
    for hs in combinations_with_replacement(range(2**n), N):
        raw = sum(weights[0, 0, *w] for w in product(*(sets[h] for h in hs)))
        assert raw == levels(hs, n, perms)
        if hs.count(full) >= d:
            assert not raw
        if hs[0] == hs[-1] and 0 < hs[0] < full:
            k = hs[0].bit_count()
            inside = hs[0] & 1
            pair = biased(n, d, k if inside else n-k)
            assert F(raw, scale) == pair[1-inside] * base
        peak = max(peak, abs(raw))
        count += 1
    peak = F(peak, scale)
    assert 1 <= peak * R_I
    if d <= n:
        # Coarse version of the upper estimate using 2 sqrt(e)+1 < 5.
        t = d-1
        r = F(t, N)
        assert (peak / base)**2 <= (5+F(t, n))**2 * (1+r)**(2*t)*(1-r*r)**(N-t)
    print(f"n={n} d={d} boxes={count} peak={peak} ratio={float(peak*R_I):.4f}")


if __name__ == "__main__":
    for h, extra in [(2, 1), (2, 3), (2, 6), (3, 3), (3, 4), (4, 3)]:
        check(h, extra)
    for h in (2, 3):
        expand(h, 3)
    for h in (64, 256, 1024, 4096):
        for extra in (int(h**0.5), int(h**0.75)):
            t = extra-1
            k = round(F(h, 2)+F(t, 6))
            plus, minus = biased(h, extra, k)
            forced = abs(plus-(-1)**(h+extra-2)*minus)/2
            print(f"n={h} d={extra} k={k} |box|/base={float(abs(plus)):.6g} "
                  f"forced/base={float(forced):.6g}")
