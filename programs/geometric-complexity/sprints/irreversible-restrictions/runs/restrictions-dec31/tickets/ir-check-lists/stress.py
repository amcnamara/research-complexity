"""Exact independent checks. Run with Python 3, with assertions enabled."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, lcm


def subsets(universe):
    return [set(s) for n in range(1, len(universe) + 1)
            for s in combinations(universe, n)]


def coverage():
    """All multiplicities. The harmonic guarantee can be met with equality."""
    cases = 0
    for n in range(1, 9):
        full = set(range(n))
        sets = subsets(full)
        scale = lcm(*(d * comb(n, d) for d in range(1, n + 1)))
        counts = [(s, scale // (len(s) * comb(n, len(s)))) for s in sets]

        def union(chosen):
            return sum(c for s, c in counts if s & chosen)

        assert union(full) == scale * sum(F(1, d) for d in range(1, n + 1))
        for chosen in sets:
            q = sum(c for s, c in counts if len(s & chosen) == 1)
            assert q == scale
            assert sum(union(chosen) - union(chosen - {j}) for j in chosen) == q
            cases += 1
    return cases


def exclusion():
    """Take every possible weight-one set at once, making exclusion easiest."""
    cases = excluded = sharp = 0
    for n in (2, 3, 4, 5):
        sets = subsets(range(n))
        values = sorted({F(-1), F(0), F(1, n - 1), F(1), F(2)})
        for w in product(values, repeat=n):
            cases += 1
            common = set(range(n))
            for s in sets:
                if sum(w[i] for i in s) == 1:
                    common &= s
            if common:
                continue
            excluded += 1
            mass = sum(max(-a, 0) for a in (*w, 1 - sum(w)))
            assert (n - 1) * mass >= 1
            if (n - 1) * mass == 1:
                sharp += 1
                assert all(a == F(1, n - 1) for a in w)
    return cases, excluded, sharp


def pair(i, j):
    return (min(i, j), max(i, j))


def center(m, n, j, delta):
    """j=-1 is the zero weight. Perturb inside the winning equalities."""
    high = {i: 2 ** (i - n) for i in range(n, m)}
    coeff = high if j < 0 else {**high, j: -1}
    q = {(i,): -a*a for i, a in coeff.items()}
    q.update({(i, l): -2*coeff[i]*coeff[l] for i, l in combinations(sorted(coeff), 2)})
    q[(n,)] -= delta
    if j >= 0:
        q[(j,)] -= delta
        q[(j, n)] += 2*delta
        for l in range(n):
            if l != j:
                q[(l, n)] = (l+1)*delta
                q[pair(j, l)] = -(l+1)*delta
    # Changes vanish on winners and sum in absolute value to less than one.
    assert (n*(n+1) + 4) * abs(delta) < 1
    return q


class Execution:
    """Each tuple holds the physical center values and one mixed child value.
    The all-tied base has its own coefficient and need not be stored."""
    def __init__(self, m, n, delta, weights, child):
        self.probes = [center(m, n, i, delta) for i in range(-1, n//2)]
        assert len(weights) == len(self.probes)
        self.w = weights
        self.zero = (F(0),) * (len(weights) + 1)
        self.strict = []
        self.raw = {c: tuple(q.get(c, 0) for q in self.probes) + (F(child.get(c, 0)),)
                    for k in (1, 2) for c in combinations(range(m), k)}

    def mx(self, a, b):
        # Direct two-slot calculation. No strict-weight threshold or
        # effective slope is used to evaluate the mixed comparison.
        self.strict.append({j for j, (x, y) in enumerate(zip(a[:-1], b[:-1])) if x != y})
        tied = max(a[-1], b[-1])
        mix = (1-sum(self.w)) * tied
        for w, x, y in zip(self.w, a, b):
            mix += w * (a[-1] if x > y else b[-1] if y > x else tied)
        return tuple(map(max, a[:-1], b[:-1])) + (mix,)

    def pos(self, a):
        return self.mx(a, self.zero)

    def norm(self, a):
        return self.mx(a, neg(a))

    def top(self, values):
        it = iter(values)
        out = next(it)
        for x in it:
            out = self.mx(out, x)
        return out

    def low(self, a, b):
        return neg(self.mx(neg(a), neg(b)))


def times(s, w):
    return tuple(s*x for x in w)


def neg(w):
    return times(-1, w)


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def difference(a, b):
    return add(a, neg(b))


def prefix(graph, m, n):
    g, w = graph, graph.raw
    p = n//2
    beta = neg(w[(n,)])
    alpha = add(*(times(F(i+1, 2), w[i, n]) for i in range(p)))
    h = [g.pos(difference(beta, times(2, g.norm(difference(alpha, times(j, beta))))))
         for j in range(p+1)]
    pi = {c: g.zero for c in w if max(c) < n}
    for i in range(p):
        radius = times(4, h[i+1])
        for l in range(n):
            key = (i,) if l == i else pair(i, l)
            source = difference(beta, w[i, n]) if i == l else neg(w[l, n])
            clipped = g.low(g.mx(neg(radius), source), radius)
            pi[key] = add(pi[key], clipped)
    x = {c: difference(w[c], v) for c, v in pi.items()}
    assert all(not any(a[:-1]) for a in x.values())
    height = g.top(g.norm(a) for a in x.values())
    d = [difference(height, g.pos(difference(height, a))) for a in h]
    assert [a[-1] for a in d] == [b*height[-1] for b in g.w]
    z = add(g.norm(difference(height, add(*d))), *map(g.norm, d))
    fields = [add(w[(i,)], *(g.pos(w[pair(i, j)]) for j in range(m) if j != i))
              for i in range(n)]
    guard = g.pos(difference(neg(g.top(fields)), times(F(1, 16), g.norm(beta))))
    e = g.pos(difference(guard, times(F(1, 4), height)))
    length = len(h) + 1
    cap = add(times(length+1, height), times(-length, z), times(F(-1, 4*m), e))
    result = dict(w)
    for c, a in x.items():
        result[c] = add(pi[c], g.low(g.pos(a), cap), neg(g.low(g.pos(neg(a)), cap)))
    assert all(result[c][:-1] == w[c][:-1] for c in w)
    assert len(g.strict) == 6*len(pi) + 2*p*n + 4*(p+1) + n*m + 2
    return result


def rows(price, n):
    # Minus the score of all x on and low bit on, or one x alone.
    ones = tuple(range(n//2)) + (n,)
    w0 = neg(add(*(price[c] for k in (1, 2) for c in combinations(ones, k))))
    indicators = [w0] + [neg(price[(i,)]) for i in range(n//2)]
    for j, r in enumerate(indicators):
        assert r[j] > 0 and all(t == 0 for i, t in enumerate(r[:-1]) if i != j)
    return indicators


def joint():
    count = 0
    for m in (12, 14, 16, 17):
        n = m - (m*m + 2*m).bit_length()
        size = n//2 + 1
        full = set(range(size))
        large = F(10**35+1, 3)
        weights = [
            ([F(1, size-1)]*size, [full - {j} for j in full]),
            ([large, 1-large, 1] + [0]*(size-3), [{0, 1}, {2}]),
            ([1, 1] + [0]*(size-2), [{0}, {1}]),
        ]
        for delta, (w, hits), sign in product((0, F(1, 10**8), F(-1, 10**19)), weights, (-1, 1)):
            child = {c: sign*(sum(c) + 2) for k in (1, 2) for c in combinations(range(n), k)}
            g = Execution(m, n, delta, w, child)
            price = prefix(g, m, n)
            r = rows(price, n)
            # The zero gadget H(-H(v)) leaves any supplied scalar exact.
            for group in hits:
                assert g.pos(neg(g.pos(add(*(r[j] for j in group))))) == g.zero
                assert g.strict[-2] == group
                assert sum(w[j] for j in group) == 1
            assert not full.intersection(*hits)
            assert all(v[-1] == 0 for v in price.values())
            count += 1
    return count


def nested():
    n = 4
    y = (2,)
    for weights, expected in [([0, 0, 0], 0), ([1, 0, 0], 0), ([0, 1, 0], 0), ([1, 1, 0], -2)]:
        g = Execution(12, n, F(1, 10**7), weights, {y: -1})
        a = g.pos(difference(g.raw[y], g.raw[(n,)]))
        b = g.pos(a)
        assert difference(b, a) == (0, 0, 0, expected)
    r = rows(g.raw, n)
    v = add(r[0], neg(r[1]), g.raw[y])
    assert v[0] > 0 > v[1] and v[-1] == -1
    assert g.pos(v)[-1] == -1


if __name__ == "__main__":
    nested()
    print("nested and opposite-slot checks passed")
    print("harmonic sublists", coverage())
    print("mass cases, no common probe, equality", *exclusion())
    print("signed prefix executions", joint())
