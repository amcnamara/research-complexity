"""Exact arithmetic checks for the two independent unary mass tests."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import prod

from words import split, transform


def interpolation():
    # Nodes are scaled by n. Interpolation at zero is invariant under
    # this scaling, so n need only be large enough to contain all nodes.
    for eta in [Q(1, 100), Q(1, 4), Q(49, 100), Q(499999, 1000000)]:
        b = 1
        while Q(1, 2**b) >= (1-2*eta)/4:
            b *= 2
        c = 4*b
        while True:
            x = Q(b, c)
            cap = 1/(1-2*x)+8*x
            gap = 1-eta-cap*(eta+Q(1, 2**b))
            if gap > 0:
                break
            c *= 2
        for s in (1, 2, 5, 17, 50):
            nodes = [b] + [c*j*j for j in range(1, s)]
            coeff = [prod(Q(t, t-u) for t in nodes if t != u) for u in nodes]
            assert sum(map(abs, coeff)) <= cap
            for h in range(s):
                assert sum(w*t**h for t, w in zip(nodes, coeff)) == int(h == 0)
        print("error", eta, "b, c", b, c, "margin at least", gap)


def sign(freq, name):
    return (-1)**((freq & name).bit_count())


def groups():
    # Use groups of three inside a 16-label list. Test the second draw
    # after removing three labels as well as the undepleted population.
    live, _ = split(16)
    g = 3
    count = 0
    for population in (live, live[3:], live[::2]+live[1:11:2]):
        d = len(population)
        for freq in range(1, 32):
            mu = Q(sum(sign(freq, x) for x in population), d)
            total = total2 = trials = 0
            for group in combinations(population, g):
                f = [sign(freq, x) for x in group]
                v = sum(f)
                total += v
                total2 += v*v
                trials += 1
                for active in range(1 << g):
                    # A missed active L row integrates to zero. Any sign
                    # from a unique required hit preserves its magnitude.
                    u = sum(f[i] for i in range(g) if active & ~(1 << i) == 0)
                    assert u == v if not active else abs(u) == int(active.bit_count() == 1)
                    count += 1
            assert Q(total, g*trials) == mu
            variance = Q(total2, g*g*trials)-mu*mu
            assert variance == Q(d-g, g*(d-1))*(1-mu*mu) <= Q(1, g)
    print("group and mask cases", count)


def inverse_blocks():
    # Actual two-row block size for n = 16. Orthogonalize from right
    # to left on the dead labels, then evaluate the same rows on live.
    live, dead = split(16)
    names = [a % 32 for a in live]
    freqs = range(32)
    mu = [Q(sum(sign(v, a) for a in dead), 16) for v in freqs]
    # Clear the denominators in both residuals before inversion.
    scale = 60
    first, last = {}, {}
    for v in freqs:
        last[v] = [sign(v, a)-mu[v] for a in live]
        for u in freqs:
            corr = 0 if v == 0 else (mu[u ^ v]-mu[u]*mu[v])/(1-mu[v]**2)
            row = [(sign(u, a)-mu[u]-corr*t)*scale for a, t in zip(live, last[v])]
            assert all(x.denominator == 1 for x in row)
            if u in (0, v):
                assert not any(row)
            first[u, v] = [int(x) for x in row]
    for v in freqs:
        assert all((x*scale).denominator == 1 for x in last[v])
        last[v] = [int(x*scale) for x in last[v]]
    counts = set()
    for j, k in permutations(range(16), 2):
        freq = [first[u, v][j]*last[v][k] for v in freqs for u in freqs]
        signed = transform(freq)
        assert not sum(signed)
        assert signed[names[j]+32*names[k]] == 1024*scale**2
        counts.add(sum(a != 0 for a in signed))
        for z, weight in enumerate(signed):
            if not weight:
                continue
            x, y = z % 32, z // 32
            if x in names:
                assert x == names[j]
                assert y not in names or y == names[k]
    print("240 two-row inversions, support sizes", sorted(counts))


def projection_blocks():
    # Check that the suffix orthogonalization has the required norms
    # without using the pinned inverse-Gram formula.
    total = 0
    for n, r in [(64, 4), (256, 8)]:
        live, dead = split(n)
        for freqs in [range(1, r+1), range(1, 2*r, 2), range(2*n-r, 2*n)]:
            rows = []
            for v in [0] + list(reversed(freqs)):
                raw = [Q(sign(v, a)) for a in dead+live]
                def dot(x, y):
                    return sum(a*b for a, b in zip(x[:n], y[:n]))
                for prev in rows:
                    scale = dot(raw, prev)/dot(prev, prev)
                    raw = [a-scale*b for a, b in zip(raw, prev)]
                assert 0 < dot(raw, raw) <= n
                assert sum(a*a for a in raw[n:]) <= 3*dot(raw, raw)
                assert all(dot(raw, prev) == 0 for prev in rows)
                rows.append(raw)
                total += 1
    print("orthogonalized rows including constants", total)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    interpolation()
    groups()
    inverse_blocks()
    projection_blocks()
