"""Exact controls for path-specific translations and pre-answer scores."""
from fractions import Fraction as F
from itertools import product
from math import prod


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def residual(row, basis):
    v = list(map(F, row))
    for w in basis:
        c = dot(v, w)/dot(w, w)
        v = [x-c*y for x, y in zip(v, w)]
    return v


def times(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def derivative(a):
    return [(i+1)*x for i, x in enumerate(a[1:])]


def integral(poly, lo, hi):
    return sum(x*(hi**i-lo**i)/i for i, x in enumerate(poly, 1))


def score_check(h, v):
    # On the tangent line the conditional density is proportional to p^M.
    # Use M=5 here, enough to test the integration identity itself.
    p = [F(1)]
    edges = []
    for x, y in zip(h, v):
        p = times(p, times([x, y], [1-x, -y]))
        if y:
            edges.append(sorted((-x/y, (1-x)/y)))
    lo = max(a for a, _ in edges)
    hi = min(b for _, b in edges)
    assert lo < 0 < hi
    dp = derivative(p)
    u, w = times(dp, dp), times(p, derivative(dp))
    # (score^4 - 3 score^2 curvature)*density/M^3
    diff = times(times(p, u), [2*a+3*b for a, b in zip(u, w, strict=True)])
    assert integral(diff, lo, hi) == 0
    # A subsequent answer weights the tangent law by a nonconstant affine
    # function. Record failures of reusing the same identity at that time.
    return integral([F(0)]+diff, lo, hi) != 0


def main():
    k = 6
    unit = [F(1)]*k
    # Positive denormalized baseline and a translated unit-interval layer.
    h = [F(j+2, 11) for j in range(k)]
    raw = [x+10+j for j, x in enumerate(h)]
    # Every path has only three queries. Their union together with ones
    # spans the whole space. Both answers obey a factor-two likelihood cap.
    def row(hist):
        j = (2**len(hist)-1 + sum(b*2**i for i, b in enumerate(hist))) % k
        return [F(1+(i == j), 3) for i in range(k)]

    nodes = [hist for d in range(3) for hist in product((0, 1), repeat=d)]
    full = [unit]
    for hist in nodes:
        v = residual(row(hist), full)
        if any(v):
            full.append(v)
    assert len(full) == k
    tangent = after = translated = complex_steps = 0
    total = [F(0)]*k
    for bits in product((0, 1), repeat=3):
        basis = [unit]
        previous = []
        leverage = [F(0)]*k
        for t, bit in enumerate(bits):
            current = row(bits[:t])
            v = residual(current, basis)
            if any(v):
                assert all(dot(v, w) == 0 for w in previous+[unit])
                if not any(bits[t:]):  # count each node once
                    tangent += 1
                    after += score_check(h, v)
            for i in range(k):
                col = [sum(w[i]*w[j]/dot(w, w) for w in basis) for j in range(k)]
                assert leverage[i] <= col[i] == dot(col, col)
                leverage[i] = col[i]
                # The integral shifts along the OLD projection. Even a
                # signed replacement gives the same prefix on this image.
                for delta in (F(-13), F(-1, 1000), F(1, 1000)):
                    changed = [x+delta*(i == j) for j, x in enumerate(raw)]
                    image = [x+delta*y for x, y in zip(raw, col)]
                    assert dot(changed, unit) == dot(image, unit)
                    for w in previous:
                        assert dot(changed, w) == dot(image, w)
                    translated += 1
            if any(v):
                basis.append(v)
            previous.append(current if bit else [1-x for x in current])
        assert len(basis) <= 4
        for i in range(k):
            S = sum(raw) - i
            real, imag = F(-6), F(8)
            assert real**2+imag**2 == 10**2
            likelihood = F(1)
            for w in previous:
                a = dot(raw, w)-i*w[i]
                q = w[i]
                u = (a+real*q)/(S+real)
                assert 0 < u < 1
                likelihood *= u
                norm = ((a+real*q)**2+(imag*q)**2)/((S+real)**2+imag**2)
                assert norm <= u**2*(1+(imag*q/(a+real*q))**2)
                complex_steps += 1
            total[i] += likelihood
    assert total == unit
    assert after > 0
    print("tangent nodes, failures after reply", tangent, after)
    print("old-span translations, complex steps", translated, complex_steps)
    print("signed input laws", len(total))


if __name__ == "__main__":
    main()
