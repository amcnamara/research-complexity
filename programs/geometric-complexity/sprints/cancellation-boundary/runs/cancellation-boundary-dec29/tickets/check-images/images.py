"""Exact support tests of the complete pyramid after small image sequences.

Each case first maps z to (A z, W z, 0), takes the successive exposed
faces on the last coordinates, then drops those coordinates. W can be empty.
For the large case group directions only when all relevant evaluations agree.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import lcm


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def cor(x):
    return x + tuple(i*j for i, j in combinations(x, 2))


def words(n):
    return [cor(x) for x in product(range(2), repeat=n)]


def forms(n):
    keys = list(range(n)) + list(combinations(range(n), 2))
    return {k: tuple(int(j == k) for j in keys) for k in keys}


def add(*terms):
    return tuple(sum(row) for row in zip(*terms, strict=True))


def times(a, row):
    return tuple(a*x for x in row)


def lex_face(points):
    """Keep the entire tied face, then evaluate both signs of the line."""
    pts = list(points)
    top = max(p[:-2] for p in pts)
    return top, [p[-2:] for p in pts if p[:-2] == top]


def short(n, ell):
    # Store positive common denominator and two integer numerators.
    for zero, x, y, z in permutations(words(n), 4):
        u, v, g = (add(q, times(-1, zero)) for q in (x, y, z))
        d = dot(g, ell)
        assert d
        sign = 1 if d > 0 else -1
        def adjust(a):
            dot_a = dot(a, ell)
            return tuple(sign*(d*i - dot_a*j) for i, j in zip(a, g))
        yield 1, abs(d), adjust(u), adjust(v)


def long(n, k, rates):
    rows = range(k+1)
    cols = range(k+1, 3*k+5)
    idx = {ij: n+i for i, ij in enumerate(combinations(range(n), 2))}
    visible = [j for j in cols if any(w[idx[i, j]] for w in rates for i in rows)]
    repetitions = 7**(len(cols)-len(visible))
    symbols = {(b-a, c-a) for a, b, c in product(range(2), repeat=3)}
    assert len(symbols) == 7
    for r in product((-1, 0, 1), repeat=len(rows)):
        for choices in product(sorted(symbols), repeat=len(visible)):
            u, v = [0]*len(rates[0]), [0]*len(rates[0])
            for i in rows:
                for j, (s, t) in zip(visible, choices):
                    u[idx[i, j]], v[idx[i, j]] = r[i]*s, r[i]*t
            yield repetitions, 1, tuple(u), tuple(v)


def folds(p):
    # Endpoints in unnormalized integral coordinates.
    pts = {(0, 0), (1, 1)}
    for i in range(p):
        h = 2**i
        pts |= {(2*h-x, y+4*h*(h-x)) for x, y in pts}
        assert pts == {(x, x*x) for x in range(2*h+1)}
    return pts


def test(n, k, p, readout, scores, line):
    m, M = n-k, 2**p
    ell = tuple(2**i if i < n else 0 for i in range(n*(n+1)//2))
    zeros = times(0, ell)
    # Include a nonzero face score whose pullback through the first map vanishes.
    prefix = [zeros] + scores
    marked = words(n)
    for w in prefix:
        best = max(dot(w, x) for x in marked)
        marked = [x for x in marked if dot(w, x) == best]
    images = {tuple(dot(f, x) for f in readout) for x in marked}
    assert images == set(words(m))

    def pull(v):
        return add(*(times(c, f) for c, f in zip(v, readout, strict=True)))

    a, b = line
    assert all(type(x) is int and abs(x) <= 12*M+6 for j in range(M+1)
               for x in add(a, times(j, b)))
    pullbacks = prefix + [pull(a), pull(b)]
    scale = lcm(*(x.denominator for w in pullbacks for x in w))
    rates = [tuple(int(scale*x) for x in w) for w in pullbacks]
    apex = tuple(w[0] for w in rates)

    def profile(x):
        return tuple(dot(w, x) for w in rates)

    # Sum each exposed factor's support. The second half of the sample
    # list evaluates the same exposed sum at the opposite prices.
    grid = [(s, j) for s in (1, -1) for j in range(M+1)]
    combined = [Fraction(0) for _ in range(len(prefix)+len(grid))]

    def accumulate(pts, num, den):
        top, pairs = lex_face(pts)
        values = [max(s*(x+j*y) for x, y in pairs) for s, j in grid]
        for i, x in enumerate(list(top)+values):
            combined[i] += Fraction(num*x, den)

    for i, col in enumerate(zip(*rates)):
        residual = add(col, times(-ell[i], apex))
        accumulate([times(s, residual) for s in (-3, 3)], 1, 1)

    entries = Counter()
    large = n >= 3*k+5
    factors = long(n, k, rates) if large else short(n, ell)
    for mult, den, u, v in factors:
        assert dot(ell, u) == dot(ell, v) == 0
        entries[den, profile(u), profile(v)] += mult
    count = sum(entries.values())
    size = 2**n
    assert count == (3**(k+1)*7**(2*k+4) if large else
                     size*(size-1)*(size-2)*(size-3))
    poly = folds(p)
    hits = 0
    for (den, u, v), mult in entries.items():
        if u == (0,)*len(prefix)+(0, 6*den*scale) and v == (0,)*len(prefix)+(-3*den*scale, 0):
            hits += mult
        accumulate((add(times(x, u), times(y, v)) for x, y in poly), mult, den)
    assert hits
    top, samples = tuple(combined[:len(prefix)]), combined[len(prefix):]
    if any(any(w) for w in prefix):
        assert top > apex[:-2]
    else:
        assert top == apex[:-2]
        assert all(z > s*(apex[-2]+j*apex[-1]) for z, (s, j) in zip(samples, grid))
    # S is a singleton or the reflection -T'. Both use the full tied faces.
    for reflect in (0, 1):
        vals = [(samples[j]+reflect*samples[M+1+j])/scale for j in range(M+1)]
        for i in range(1, M):
            second = vals[i-1]+vals[i+1]-2*vals[i]
            assert second >= 6
            assert min(second+l+r-2*c for l, c, r in product((-1, 1), repeat=3)) >= 2
    return count

def main():
    small_line = ((0, -3, 3), (6, 0, -6))
    # Every linear automorphism of the two-bit simplex fixes zero.
    for x, y, z in permutations(words(2)[1:]):
        readout = [(a, b, c-a-b) for a, b, c in zip(x, y, z)]
        for p in (1, 2, 4):
            assert test(2, 0, p, readout, [], small_line) == 24
    print("18 simplex cases, including both signs and the minimal sample grid")
    f = forms(3)
    print("Deletion with two preimages per vertex:",
          test(3, 1, 3, [f[0], f[1], f[0, 1]], [], small_line))
    # On the first face flip the first bit. Off that face add a large
    # rational multiple of x0 - x02, invisible to the surviving words.
    shear = Fraction(10**12+1, 997)
    for n in (3, 4):
        f = forms(n)
        ws = [f[2]]
        if n == 4:
            ws.append(add(times(-1, f[3]), times(-2, f[2])))
        null = add(f[0], times(-1, f[0, 2]))
        base = [add(f[2], times(-1, f[0])), f[1], add(f[1], times(-1, f[0, 1]))]
        readout = [add(a, times(i*shear, null)) for i, a in enumerate(base, 1)]
        print("Sheared short case", n, test(n, n-2, 2, readout, ws, small_line))

    # At the large-case thresholds, flip all nonpivot bits when the pivot
    # is set, or constrain the deleted bit to equal the pivot.
    f = forms(5)
    a = [f[0]] + [add(f[i], f[0], times(-2, f[0, i])) for i in range(1, 5)]
    a += [add(f[0], times(-1, f[0, j])) if i == 0 else
          add(f[i, j], f[0], times(-1, f[0, i]), times(-1, f[0, j]))
          for i, j in combinations(range(5), 2)]
    print("Five-bit reference change", test(5, 0, 3, a, [],
          (times(3, f[0, 2]), times(-6, f[0, 1]))))
    f = forms(8)
    g = forms(7)
    w = add(times(2, f[0, 7]), times(-1, f[0]), times(-1, f[7]))
    a = [add(f[t], times((i+1)*shear, w)) for i, t in enumerate(g)]
    print("Eight-bit exposed equality and shear", test(8, 1, 3, a, [w],
          (times(-3, g[1, 3]), times(6, g[1, 2]))))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
