"""Exact two-dimensional chart checks for the fixed mode 01 mask losses."""
from bisect import bisect_left
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random

k, r, H = 9, 3, 2
edges = list(combinations(range(k), 2))
forms = list(product(range(H + 1), repeat=2))
coeffs = [tuple(2 - r * (v[i] + v[j]) + r*(r-1)*v[i]*v[j] for i, j in edges)
          for v in product(range(2), repeat=k)]
bound = H * max(sum(map(abs, b)) for b in coeffs)
rays = sorted(((a, b) for a, b in product(range(bound+1), repeat=2)
               if gcd(a, b) == 1), key=lambda x: F(x[1], sum(x)))
angles = [F(b, a+b) for a, b in rays]


def val(f, x):
    return f[0]*x[0] + f[1]*x[1]


def dot(b, z):
    return sum(u*v for u, v in zip(b, z, strict=True))


def chart_checks():
    # Every adjacent pair in the positive quadrant, including tied endpoints.
    cuts = tied = 0
    for i in range(len(rays)-1):
        u, v = rays[i:i+2]
        table = sorted((val(f, u), val(f, v)) for f in forms)
        assert table == sorted(table, key=lambda pair: pair[1])
        for a, b in ((1, 0), (1, 1), (1, 10**61), (10**61, 1)):
            z = [a*x + b*y for x, y in table]
            for pos, scale in enumerate((a, b)):
                for j in range(1, len(table)):
                    gap = table[j][pos] - table[j-1][pos]
                    if not gap:
                        tied += 1
                        continue
                    # On the sorted actual choices the two closest values
                    # suffice for the clipped threshold, even at zero scale.
                    assert z[j] - z[j-1] >= scale * gap
                    if b == 1 and a == 1:
                        for h, w in enumerate(z):
                            flag = min(scale * gap, max(0, w - z[j-1]))
                            assert flag == int(h >= j)*scale*gap
                    cuts += 1
    print("sectors, gaps checked, equal levels", len(rays)-1, cuts, tied)


def test_contact():
    rng = Random(507)
    bad = broadened = total = 0
    # Synthetic assignments challenge the sign implication even off the hull.
    for i in list(range(0, len(rays)-1, 137)) + [bisect_left(angles, F(1, 2))]:
        # Alternate marked rays and the two endpoints at a repeated level.
        for u, v in (rays[i:i+2], rays[i:i+2][::-1]):
            fibers = {}
            for f in forms:
                fibers.setdefault(val(f, u), []).append(val(f, v))
            for repeat in range(4):
                codes = [rng.choice(forms) for _ in edges]
                z = [val(f, u) for f in codes]
                for b in rng.sample(coeffs, 25) + [coeffs[1], coeffs[3], coeffs[7]]:
                    total += 1
                    if dot(b, z) >= 0:
                        continue
                    bad += 1
                    extreme = [(max if c >= 0 else min)(fibers[l]) for c, l in zip(b, z)]
                    other = [val(f, v) for f in codes]
                    broadened += int(other != extreme)
                    assert dot(b, other) <= dot(b, extreme) <= 0
                    assert dot(b, z) + (10**49)*dot(b, extreme) < 0
    # Explicit bad pair reading on a collision ray with free second entries.
    u, v = (1, 0), (bound, 1)
    z = [int(8 in e) for e in edges]
    b = coeffs[1]
    assert dot(b, z) < 0
    extreme = [bound*l + (H if c >= 0 else 0) for c, l in zip(b, z)]
    assert dot(b, extreme) <= 0
    # A missing sign cut. Uniform triples with one pin and two of three labels.
    A = [int(8 in e and min(e) < 3) for e in edges]
    B = [int(max(e) < 3) for e in edges]
    assert dot(b, A) == -3 and dot(b, B) == 6
    assert 2*dot(b, A) + dot(b, B) == 0
    assert F(1, 3) in angles
    assert bad > 0
    print("normalized slices, strict violations, widened choices", total, bad, broadened)


def actual():
    masks = [set(A) for A in combinations(range(k), r)]
    examples = [((0, 4), (13, 22)), ((5, 11), (47, 0)), ((5, 46), (56, 78))]
    paid = ties = zeros = 0
    for left, right in examples:
        data = [tuple(sum(i in masks[a] and j in masks[a] for a in block)
                      for block in (left, right)) for i, j in edges]
        for weight in (0, 1, 2, 7, 11, 50, 99, 100, 10**50):
            t = (weight, 100 if weight != 100 else 0)
            p = max(1, bisect_left(angles, F(t[1], sum(t))))
            u, v = rays[p-1:p+1]
            det = u[0]*v[1] - v[0]*u[1]
            a, c = t[0]*v[1] - t[1]*v[0], u[0]*t[1] - u[1]*t[0]
            assert min(a, c) >= 0 and det > 0
            zeros += int(a*c == 0)
            y, z, w = ([val(f, ray) for f in data] for ray in (t, u, v))
            for b in coeffs:
                loss = dot(b, y)
                assert loss >= 0 and loss*det == a*dot(b, z) + c*dot(b, w)
                assert a*dot(b, z) >= 0 and c*dot(b, w) >= 0
                ties += int(loss == 0)
                paid += 1
    print("word identities, exact ties, boundary rows", paid, ties, zeros)


if __name__ == "__main__":
    chart_checks()
    test_contact()
    actual()
