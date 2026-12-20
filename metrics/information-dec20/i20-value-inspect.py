"""Exact finite checks for a hard adaptive inspection cap."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt


def read(a, b, blank, k):
    if (blank >> k) & 1:
        return 4
    return ((a >> k) & 1) + 2*((b >> k) & 1)


def inspect(a, b, blank, seed, n):
    # Next position depends on whether the first is blank and on both
    # components when revealed. Transcript records all revealed symbols.
    x = read(a, b, blank, seed)
    k = (seed + 1 + (x % (n-1))) % n
    y = read(a, b, blank, k)
    return (seed, x, k, y), (x+3*y+k).bit_count() % 2


def successes(a, b, blank, seed, n, width):
    path, reply = inspect(a, b, blank, seed, n)
    # Send width consecutive bits of the first input starting at reply.
    # The second component copies reveals and guesses zero on blanks.
    known = ((1 << width)-1) << reply
    return path, (not (a & blank & ~known), not (b & blank))


def adaptive(n, width):
    m = 2
    l = n-m
    total, both, neither = Counter(), Counter(), Counter()
    counts = Counter()
    for seed, a, b, blank in product(range(n), *([range(2**n)]*3)):
        path, ok = successes(a, b, blank, seed, n, width)
        i = (path[1] == 4) + (path[3] == 4)
        j = blank.bit_count()-i
        counts[i, j] += 1
        total[path, j] += 1
        both[path, j] += all(ok)
        neither[path, j] += not any(ok)
    for (i, j), value in counts.items():
        assert value == n * 4**n * comb(m, i) * comb(l, j)
    comparisons = strict = 0
    residual = 0
    for (path, j), size in total.items():
        assert size == total[path, 0] * comb(l, j)
        i = (path[1] == 4) + (path[3] == 4)
        for k in range(j, l+1):
            joint = Q(both[path, j], size)
            fail = Q(neither[path, k], total[path, k])
            charge = Q(2**(1+width), 2**(2*i+j+k))
            assert joint <= fail + charge
            strict += (charge < 1 and joint > 0)
            comparisons += 1
        residual += size * min(1, Q(2**(2+width), 2**(2*i+l)))
    assert sum(both.values()) <= (1-Q(1, l))*sum(neither.values()) + residual
    print(n, width, "comparisons, nontrivial charges, surplus count",
          comparisons, strict, sum(both.values()) - sum(neither.values()))


def divergence_power(a, b):
    # 2^(b D(a/b))
    return Q((2*a)**a * (2*(b-a))**(b-a), b**b)


def rates():
    # At lambda=1/2 the inspected tilt is u=r−1/2.
    for a in (709, 710):
        sign = divergence_power(a-500, 1000) > divergence_power(a, 1000)**2
        assert sign == (a == 709)
    # Ternary at .7d. Raise the converse comparison to 10 bits
    # and the sufficient comparison to 20 bits.
    assert divergence_power(7, 10) < Q(18, 13)**4 / Q(3, 2)
    assert divergence_power(5, 16) < Q(3, 2)**14 / Q(5, 4)**20
    print("half-sample root bracket and ternary comparisons passed")


def finite_ternary():
    n = 30000
    m = 4*n//5
    l = n-m
    margin = isqrt(l)+1
    cutoff = 7*n//20-l//2-margin
    # Public race labels, rounded up to a power of two.
    scale = n*n*Q(3, 2)**(7*n//10)
    bits = (int(scale)).bit_length()
    assert scale <= 2**bits <= 2*scale
    trigger_floor = Q(comb(m, cutoff), 2**m)
    conditional_loss = Q(l, 4*margin**2) + Q(1, n*n)
    primary_loss = Q(5, 4)**n / 2**bits
    assert primary_loss < trigger_floor * (1-2*conditional_loss)
    print("ternary length, inspections, trigger cutoff, forward bits",
          n, m, cutoff, bits)


if __name__ == "__main__":
    adaptive(4, 3)
    adaptive(5, 1)
    rates()
    finite_ternary()
