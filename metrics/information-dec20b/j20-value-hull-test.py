"""Exact finite checks for histogram recognition. Standard library only."""
from fractions import Fraction as F
from itertools import accumulate, product
from math import comb


def column(m, b):
    # Integer weights. Includes b=0 and m with 0**0=1.
    return [(comb(m, a)*b**a*(m-b)**(m-a))**3 for a in range(m+1)]


def exact_layers(m):
    rows = [column(m, b) for b in range(m+1)]
    # Interior modes yield the symmetric-pair identity also away from the mode.
    pairs = 0
    for h in rows[1:-1]:
        for a in range(1, m):
            for t in range(1, min(a, m-a)+1):
                assert h[a-t]*h[a+t]*comb(m, a)**6 == h[a]**2*(comb(m, a-t)*comb(m, a+t))**3
                pairs += 1
    lo, hi = m//4, m-m//4
    k = hi-lo+1
    tests = 0
    for hit in product((0, 1), repeat=k):
        s = sum(hit)
        acc = list(accumulate(hit, initial=0))
        # D/k bounds |S ∩ J| - s |J| / k for every interval, including empty.
        D = max(k*(acc[j]-acc[i])-s*(j-i)
                for i in range(k+1) for j in range(i, k+1))
        for h in rows:
            a = h[lo:hi+1]
            peak = max(a)
            left = a.index(peak)
            assert a[:left+1] == sorted(a[:left+1])
            assert a[left:] == sorted(a[left:], reverse=True)
            assert k*sum(x*y for x, y in zip(hit, a)) <= s*sum(a)+D*peak
            tests += 1
    return pairs, tests


def uniform_error(m):
    # Exact TV of uniform on middle interval from average of natural columns.
    I = range(m//4, m-m//4+1)
    totals = [F(0)]*(m+1)
    for b in I:
        row = column(m, b)
        z = sum(row)
        totals = [x+F(y, z) for x, y in zip(totals, row)]
    return sum(abs(v-int(i in I)) for i, v in enumerate(totals))/(2*len(I))


if __name__ == "__main__":
    p, s = zip(*(exact_layers(m) for m in range(4, 21)))
    print(sum(p), "symmetric ratios,", sum(s), "interval tests")
    errors = [uniform_error(m) for m in (16, 32, 64, 128)]
    assert all(x > y for x, y in zip(errors, errors[1:]))
    print("average tilt TV", [round(float(e), 6) for e in errors])
    # Integer rounding and the strict Wu–Yang error threshold.
    k = 2000
    checked = 0
    for size in range(1, k+1):
        for high in (False, True):
            if size <= k*F(1, 250) and high:
                continue
            if size >= k*F(249, 250) and not high:
                continue
            guess = round(k*F(251 if high else 249, 500))
            assert abs(guess-size) < k*F(4995, 10000)
            checked += 1
    print(checked, "support decisions")
