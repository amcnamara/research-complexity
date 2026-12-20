"""Finite exact tests of the endpoint simulator for two hidden states.

The posterior stores both initial and current hidden states. At any layer
the two rows of the future output law average to the uniform law, so
the maximum-volume constraint reduces to a scalar interval.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product

bits = (0, 1)
half = F(1, 2)
pairs = list(product(bits, repeat=2))


def matrices(a, b):
    # P(sign=0,next=j | hidden=i) has first row a/8,b/8.
    # Each sign matrix is column balanced.
    return tuple(tuple(tuple(F(z if x == i else 4-z, 8) for z in (a, b))
                       for i in bits) for x in bits)


def apply(v, matrix):
    return tuple(sum(v[2*i+j]*matrix[j][k] for j in bits) for i, k in pairs)


def point(j):
    return tuple(F(j == k) for k in range(4))


def extremes(marginal, left, right):
    lo, hi = half-marginal, half+marginal
    assert lo <= left <= hi and left + right == 1
    if not marginal:
        return [(half, F(1))]
    return [(lo, (hi-left)/(hi-lo)), (hi, (left-lo)/(hi-lo))]


def split(v, radius):
    # Vertices at each current-state marginal endpoint have deterministic
    # initial state conditional on current state.
    assert sum(v) == 1
    if radius == half:
        return {point(j): q for j, q in enumerate(v) if q}
    a = v[0]+v[2]
    b = v[1]+v[3]
    out = Counter()
    for u, mass in extremes(radius, a, b):
        for i, j in pairs:
            w = mass*v[2*i]/a*v[2*j+1]/b
            if w:
                z = tuple(u*int(k == 2*i)+(1-u)*int(k == 2*j+1) for k in range(4))
                out[z] += w
    assert all(sum(q*z[i] for z, q in out.items()) == v[i] for i in range(4))
    return out


def test(schedule, eta):
    m = len(schedule)
    kernels = [matrices(*ab) for ab in schedule]
    radii = []
    for t in range(m+1):
        cap = F(0)
        for suffix in product(bits, repeat=m-t):
            d = point(0)
            for j, x in enumerate(suffix, t):
                d = apply(d, kernels[j][x])
            cap = max(cap, abs(sum(d)*2**len(suffix)-1))
        radii.append(min(half, eta*16**t/(2*cap)) if cap else half)
    initial = (half+radii[0]/2, F(0), F(0), half-radii[0]/2)
    mixture = split(initial, radii[0])

    @cache
    def transition(t, z, x):
        vec = apply(z, kernels[t][x])
        mass = sum(vec)
        assert abs(2*mass-1) <= eta*16**t
        return mass, split(tuple(q/mass for q in vec), radii[t+1])

    def advance(v, t, x, fair):
        dest = Counter()
        for z, w in v.items():
            q, post = transition(t, z, x)
            for y, c in post.items():
                dest[y] += w*c*(half if fair else q)
        return dest

    tv = F(0)
    widths = [set() for _ in range(m+1)]
    for word in product(bits, repeat=m):
        v = initial
        g = f = mixture
        for t, x in enumerate(word):
            widths[t].update(f)
            v = apply(v, kernels[t][x])
            g = advance(g, t, x, False)
            f = advance(f, t, x, True)
        widths[-1].update(f)
        assert sum(f.values()) == F(1, 2**m)
        for j in range(4):
            assert g[point(j)] == v[j]
            tv += abs(v[j]-f[point(j)])/2
        if all(ab == (4, 0) for ab in schedule):
            assert all(not v[j] or (j//2 ^ (j%2)) == sum(word)%2 for j in range(4))
    assert tv <= sum(eta*16**t for t in range(m))
    peak = max(map(len, widths))
    assert peak <= 8
    return 2**m, transition.cache_info().currsize, peak, int(tv > 0)


if __name__ == "__main__":
    cases = []
    for n in (3, 5, 7):
        for pat in [[(4, 0)], [(3, 2)], [(4, 4), (1, 2)],
                    [(4, 0), (4, 1), (0, 4)], [(2, 3), (1, 2), (4, 0)]]:
            for err in (F(0), F(1, 16**(n+2))):
                cases.append(test((pat*n)[:n], err))
    words, transitions, peaks, changed = zip(*cases)
    print("cases", len(cases), "words", sum(words), "vertex updates", sum(transitions),
          "peak", max(peaks), "nonzero TV", sum(changed))
