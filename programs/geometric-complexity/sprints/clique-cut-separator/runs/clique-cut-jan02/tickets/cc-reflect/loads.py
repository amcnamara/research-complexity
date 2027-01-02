"""Active factor tests on both orders, using exact scaled integers."""
from itertools import product
from math import comb, isqrt
from fractions import Fraction
from packed import folded, coded


def radii(bits, lo, hi, tail):
    result = {}
    for j in reversed(range(lo, hi)):
        radius = (1 << (len(bits)-j-1)) + tail
        assert radius >= 1
        result[j] = radius
        tail = (2*bits[j]-1)*radius
    return result


def factor(xs, ys, width, num, den):
    # Final block uses at least two bits by grouping from the right.
    n = len(xs[0])
    left = [{} for _ in xs]
    right = [{} for _ in ys]
    for hi in range(n, 0, -width):
        lo = max(0, hi-width)
        max_tail = (1 << (n-hi)) - 1
        ends = [-max_tail, max_tail] if max_tail else [0]
        for word in {y[lo:hi] for y in ys}:
            for t in ends:
                key = hi, word, t
                y0 = (0,)*lo + word + (0,)*(n-hi)
                b = radii(y0, lo, hi, t)
                for i, x in enumerate(xs):
                    a = radii(x, lo, hi, folded(x[hi:])[0])
                    total = sum(a[j]*b[j] for j in b if x[j] != y0[j])
                    value = den*total - (num if hi == n else 0)
                    assert value >= 0
                    if value:
                        left[i][key] = value
                for j, y in enumerate(ys):
                    if y[lo:hi] != word:
                        continue
                    tail = folded(y[hi:])[0]
                    weight = Fraction(tail+t, 2*t) if t else Fraction(1)
                    assert 0 <= weight <= 1
                    if weight:
                        right[j][key] = weight
    return left, right


def trial(n, code, width, num, den):
    base = list(product(range(2), repeat=n-2))
    xs = [code(p+(0, 0)) for p in base]
    inverse = {folded(word)[0]: word for word in product(range(2), repeat=n)}
    values = [folded(x)[0] for x in xs]
    ys = [inverse[z+2] for z in values]
    left, right = factor(xs, ys, width, num, den)
    q = (n+width-1)//width
    assert max(map(len, right)) <= 2*q
    assert len(set().union(*right)) <= q*2**(width+1)
    limits = {}
    for row in left:
        for k, v in row.items():
            limits[k] = max(limits.get(k, 0), v)
    r = 1 << n
    a = [{k for k, v in row.items() if v*r > limits[k]} for row in left]
    b = [{k for k, v in col.items() if limits.get(k, 0)*v > den*r} for col in right]
    for i, z in enumerate(values):
        assert not a[i] & b[i]
        for j, t in enumerate(values):
            diff = (z-t)//2-1
            entry = sum(left[i].get(k, 0)*v for k, v in right[j].items())
            assert entry == den * diff**2 - num
            if entry > den*r*min(len(left[i]), len(right[j])):
                assert a[i] & b[j]
    # Greedy subcollection and the permutation inequality.
    spacing = 3 + isqrt(2*q*r)
    family = []
    for i in sorted(range(len(values)), key=values.__getitem__):
        if not family or values[i]-values[family[-1]] >= 2*spacing:
            family.append(i)
    for i, j in product(family, repeat=2):
        assert bool(a[i] & b[j]) == (i != j)
    assert sum(Fraction(1, comb(len(a[i])+len(b[i]), len(a[i]))) for i in family) <= 1
    return len(xs)**2, len(family)*(len(family)-1)


if __name__ == "__main__":
    tests = [trial(n, code, width, num, den)
             for n in (5, 7, 8) for code in (coded, lambda x: x)
             for width in (2, 3, n) for num, den in ((0, 1), (1, 2**127), (1, 1))]
    print("Tables, pairs and spaced crosses", len(tests), *map(sum, zip(*tests)))
