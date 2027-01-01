"""Exact controls for the grid reduction. No LP solver or floating point."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial

r, k = 3, 9
edges = list(combinations(range(k), 2))
d = len(edges)
H = factorial(d) << (k*(d-1))
# The fourth power avoids floating-point estimates of the exponent ceiling.
fourth = (8*H)**(4*d) << (d*(d+1))
U = 1 << (((fourth-1).bit_length()+3)//4)
assert (U//2)**4 < fourth <= U**4
J = (4*H*U+1).bit_length()
L = 1 << J
N = 2*d*d*J
assert L//2 < 4*H*U+2 <= L
T = 1 << (J+173)  # strictly finer than the digit scale
masks = list(combinations(range(k), r))


def mask(ids):
    return tuple(int(i in ids and j in ids) for i, j in edges)


def form(s, t, v):
    # Word loss multiplied by six.
    return tuple(2*t*(1-s) + 3*(s-t)*(v[i]+v[j]) + 6*v[i]*v[j] for i, j in edges)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def sign(x):
    return (x > 0) - (x < 0)


def evaluate(digits, base):
    # Common scaling by base^(length-1).
    out = 0
    for digit in digits:
        out = base*out + digit
    return out


def comb(a, b, c):
    return tuple(a*x + b*y + c*z for x, y, z in zip(X, Y, Z))


X, Y, Z = mask((0, 1, 2)), mask((3, 4, 5)), mask((6, 7, 8))
free = tuple(int(j <= 4 or (i, j) == (5, 6)) for i, j in edges)
cut = tuple(-1 if (i, j) == (5, 6) else int(5 in (i, j)) for i, j in edges)


def word_tests():
    # The isolated edge has no third vertex with which to make a triangle.
    assert dot(cut, free) < 0 and all(dot(cut, mask(ids)) >= 0 for ids in masks)
    forms = []
    for s, t, *v in product(range(2), repeat=k+2):
        a = form(s, t, v)
        assert sum(map(abs, a)) <= H and dot(a, free) >= 0
        for ids in masks:
            j = sum(v[i] for i in ids)
            assert dot(a, mask(ids)) == 6*(t*(1-s)+(s-t)*j+j*(j-1)//2) >= 0
        forms.append(a)
    print("pure mask and word pairs:", len(masks)*len(forms))
    return forms


def pack(digits):
    # Fill signed fields by radix blocks, with all omitted suffix bits zero.
    fields = [0, 0]
    for z in digits:
        fields[0] = L*fields[0] + max(z, 0)
        fields[1] = L*fields[1] + max(-z, 0)
    p, q = [f << (J*(d-len(digits))) for f in fields]
    value = evaluate(digits, L) << (J*(d-len(digits)))
    assert p-q == value
    # The same value with nearly saturated simultaneous positive/negative fields.
    shift = (1 << (d*J)) - 1 - max(p, q)
    assert shift > 0 and (p+shift)-(q+shift) == value
    assert max(p+shift, q+shift).bit_length() <= d*J
    return value


def traces(forms):
    # For each trace the chosen denominators are one. No assertion that
    # a particular implementation of simultaneous approximation selects them.
    cases = [
        ([X], True), ([X, Y], True), ([X, comb(0, -1, 0)], False),
        ([comb(1, 0, 1)], True), ([comb(1, 0, 1), comb(0, 1, -1)], True),
        ([comb(1, 0, 1), comb(-1, 1, 0)], True), ([X, Y, Z], True),
        ([free], True), ([tuple(-a for a in free)], False)
    ]
    checks = tied = 0
    for blocks, in_word_cone in cases:
        for start in range(len(blocks)):
            columns = list(zip(*blocks[start:]))
            scale = T**(len(blocks)-start-1)
            residual = [evaluate(c, T) for c in columns]
            assert max(map(abs, residual)) == scale
            next_residual = [v-scale*x for v, x in zip(residual, blocks[start])]
            assert 4*H*max(map(abs, next_residual)) <= scale
        packed = [pack(c) for c in zip(*blocks)]
        assert any(packed)
        ok = True
        for b in forms + [cut]:
            digits = [dot(b, block) for block in blocks]
            real = evaluate(digits, T)
            grid = evaluate(digits, L)
            assert sign(real) == sign(grid)
            if b is not cut:
                ok &= grid >= 0
            checks += 1
            tied += (real == 0)
        assert ok == in_word_cone
    assert pack([0]) == 0
    print("sign comparisons and exact zeros:", checks, tied)


def exact_caps():
    count = 0
    scales = [1, -1, 1 << 47, -(1 << 47)]
    # Unequal signed intervals, simultaneous encodings, fractional q.
    for bits in product(range(2), repeat=4):
        for q in [F(-7, 3), F(-1, 7), F(0), F(12, 5)]:
            capped = exact = 0
            for u, a in zip(bits, scales):
                lo, hi = sorted([a*F(-7, 3), a*F(12, 5)])
                capped += min(hi*u, a*q - lo*(1-u))
                exact += a*q*u
            assert capped == exact == q*dot(bits, scales)
            count += 1
    print("signed two-cap maxima:", count)


def fraction_test():
    # Trim a single corner from a four-bit cube. The added vertices
    # move distance eps on exactly one edge incident to that corner.
    words = list(product(range(2), repeat=4))
    eps = F(1, 2**211)
    tiny = F(1, T)
    scale = (1, 1, tiny, tiny)

    def compare(u, z, s):
        b = [a*v for a, v in zip(s, u)]
        gap = sum(b) - sum((2*w-a)*x for a, w, x in zip(s, b, z))
        assert gap == sum(a*abs(v-x) for a, v, x in zip(s, u, z))
        return gap

    count = 0
    for forbidden in words:
        keep = [w for w in words if w != forbidden]
        corners = keep + [tuple((x+(1-2*x)*eps) if j == i else x
                                for j, x in enumerate(forbidden)) for i in range(4)]
        for u in words:
            gap = min(compare(u, z, scale) for z in corners)
            assert gap == (eps*tiny if u == forbidden else 0)
            count += 1
        # Missing the last bit's cost allows a false zero even though
        # this vertex is excluded.
        assert min(compare(forbidden, z, scale[:3]+(0,)) for z in corners) == 0
        # The mandatory cube slacks for one coordinate absorb a constant.
        for u in keep:
            dist = sum(a != b for a, b in zip(u, forbidden))
            shift = eps/3
            assert dist-shift == (dist-eps) + (eps-shift)*(u[0]+(1-u[0]))
    print("weighted corner tests:", count)


def losers(forms):
    # Q is a segment whose endpoints evaluate two disjoint pair coordinates.
    counts = [0, 0]
    for change in [(0, 0, 0), (0, 1, -1), (-1, 1, 0)]:
        w = comb(T+change[0], change[1], T+change[2])
        mass = sum(w)//3
        assert mass == 2*T
        left, right = w[edges.index((0, 1))], w[edges.index((6, 7))]
        for q in [left, right]:
            deficit = max(left, right)-q
            assert deficit in (0, 1)
            for form_x in forms:
                A = dot(form_x, w)
                # One atom per pure mask plus the two ordinary segment slacks.
                mask_part = sum((T*base+delta)*dot(form_x, mask_x)
                                for base, delta, mask_x in zip([1, 0, 1], change, [X, Y, Z]))
                assert 0 <= A == mask_part
                assert A+6*deficit == mask_part+6*max(0, left+right-2*q)
                counts[deficit] += 1
    print("contact and losing entries:", *counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    print("r, d, J, N:", r, d, J, N)
    forms = word_tests()
    traces(forms)
    exact_caps()
    fraction_test()
    losers(forms)
