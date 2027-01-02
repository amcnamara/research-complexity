"""Finite exact checks of the section and kernel. No search for separators."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial


def g(j):
    return (j-1)*(j-2)//2


def subsets(xs, cap):
    for n in range(cap+1):
        yield from combinations(xs, n)


def add(law, w, *labels):
    assert len(set(labels)) == len(labels)
    law[tuple(sorted(labels))] += w


def moments(law):
    out = Counter()
    for labels, weight in law.items():
        for j in subsets(labels, 2):
            out[j] += weight
    return out


def normal(law):
    """Markers -2,-1. Cut chooses odd endpoint of pair i iff x_i=1.
    Return the tight remainder and coefficients in the even-endpoint basis."""
    rem, coef = Counter(), Counter()
    a, c = -2, -1

    def reduce_term(w, ij):
        if not w:
            return
        if any(i < 0 for i in ij) or (len(ij) == 2 and ij[0] ^ ij[1] == 1):
            add(rem, w, *ij)
            return
        if all(i % 2 == 0 for i in ij):
            add(coef, w, *(i//2 for i in ij))
            return
        i = next(u for u in ij if u % 2)
        k = i-1
        rest = tuple(u for u in ij if u != i)
        reduce_term(w, rest)
        reduce_term(-w, (k, *rest))
        for pair in ((a, i), (a, k), (i, k, *rest)):
            add(rem, w, *pair)
        add(rem, -w, a)
        add(rem, -w, a, i, k)

    for js, w in law.items():
        n = len(js)
        reduce_term(w*g(n), ())
        for i in js:
            reduce_term(w*(2-n), (i,))
        for pair in combinations(js, 2):
            reduce_term(w, pair)
    for js, w in coef.items():
        for i in js:
            add(rem, w, a, 2*i)
        add(rem, (1-len(js))*w, a)
        add(rem, -w, a, c)
        add(rem, w, c)
    return rem, coef


def section(coef):
    out = Counter()
    a, c = -2, -1
    for js, w in coef.items():
        add(out, w, *(2*i for i in js))
        for i in js:
            add(out, -w, a, 2*i)
        add(out, (len(js)-1)*w, a)
        add(out, w, a, c)
        add(out, -w, c)
    return out


def evaluate(coef, x):
    return sum(v for js, v in coef.items() if all(x[i] for i in js))


def base(m, rich=True):
    t, u = (-2, -1), tuple(range(2*m))
    types = (tuple((i,) for i in t), (t,), tuple(product(t, u)),
             tuple((i, i+1, j) for i in u[::2] for j in u if j//2 != i//2),
             tuple((i, i+1) for i in u[::2]), tuple((a, i, i+1) for a in t for i in u[::2]))
    out = Counter()
    for group, mass in zip(types, (2, 2, 1, 1, 1, 1) if rich else (2, 2, 2, 2)):
        for js in group:
            add(out, Q(mass, 8*len(group)), *js)
    return out


def check_kernel(m):
    center = base(m)
    old, new = map(moments, (base(m, False), center))
    assert all(new[k] == old[k] for k in new if len(k) <= 1)
    count = 0
    for js in subsets(range(-2, 2*m), m+2):
        law = {js: 1}
        rem, coef = normal(law)
        assert all(center[k] > 0 for k, v in rem.items() if v)
        assert sum(map(abs, rem.values())) <= 100*(len(js)+1)**2
        restored = section(coef)
        restored.update(rem)
        assert moments(restored) == moments(law)
        for x in product((0, 1), repeat=m):
            cut = {-2, -1} | {2*i+b for i, b in enumerate(x)}
            assert evaluate(coef, x) == g(len(cut.intersection(js)))
            count += 1
    print("kernel evaluations", count)

def check_section(m):
    R = m+2
    f = 3*R-2*m-2
    labels = tuple(range(-2, 2*m+f))
    count = 0
    for cc in [(0, 0, 0, 0), (1, -1, -1, 1), (0, -3, 2, 4), (1, -1, 2, -3)]:
        coef = dict(zip(subsets(range(m), 2), cc))
        d = section(coef)
        assert all(not v for k, v in moments(d).items() if len(k) < 2)
        total = 8*2*(2*m)*(2*m-2)*f*(f-1)*2**24
        combined = Counter({k: v*total for k, v in base(m).items()})
        combined.update({k: v*f*(f-1) for k, v in d.items()})
        # Sum actual completed masks first. Only then read raw pairs.
        completed = Counter()
        for js, val in combined.items():
            for fill in combinations(range(2*m, 2*m+f), R-len(js)):
                add(completed, Q(val, comb(f, R-len(js))), *js, *fill)
        mom = moments(completed)
        assert mom[()] == total
        assert all(mom[p].denominator == 1 and mom[p] > 0 for p in combinations(labels, 2))
        for cut in subsets(labels, len(labels)):
            loss = total - sum(mom[i,] for i in cut) + sum(mom[ij] for ij in combinations(cut, 2))
            if (-2 in cut and -1 in cut and max(cut) < 2*m and
                    all((2*i in cut) != (2*i+1 in cut) for i in range(m))):
                assert loss == f*(f-1)*evaluate(coef, [2*i+1 in cut for i in range(m)])
            else:
                assert loss > 0
            count += 1
    print("completed cuts", count)


def check_repeated():
    count = 0
    for a in range(5):
        for b in product(range(1, 5), repeat=3):
            for x in product((0, 1), repeat=3):
                t = sum(w*i for w, i in zip(b, x))
                c = g(sum(x)) if not a else g(a)
                lin = sum((g(a+w)-g(a) if a else g(w))*i for w, i in zip(b, x))
                cross = sum((b[i]*b[j]-(a == 0))*x[i]*x[j]
                            for i, j in combinations(range(3), 2))
                assert min(c, lin, cross) >= 0 and g(a+t) == c+lin+cross
                count += 1
    print("repeated literals", count)


def width_bounds(r):
    k = 3*r
    d = comb(k, 2)
    l = factorial(d).bit_length()-1 + k*(d-1)
    lo = d*(2+l+(d*(d+1)+3)//4 + d*(3+l))
    hi = lo+d*(2+d)
    return lo, hi


def check_widths():
    for r in (3, 4, 8, 20, 50):
        m = 3*r+2
        w = width_bounds(r)[0]
        for R, t in [(m+2, 2), (2*m, m+1)]:
            f = 3*R-2*m-t
            D = 8*t*(t-1)*(2*m)*(2*m-2)*f*(f-1)
            assert 5*width_bounds(r)[1] < width_bounds(R)[0]
            assert (D*10**6*R**12).bit_length() < w//4-5
    print("width bounds", 10)


if __name__ == "__main__":
    check_repeated()
    check_kernel(4)
    check_section(2)
    check_widths()
