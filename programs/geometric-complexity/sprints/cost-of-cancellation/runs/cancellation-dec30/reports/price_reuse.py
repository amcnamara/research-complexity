"""Finite checks for common-price reuse. Only small integer arrays are used."""
from fractions import Fraction
from itertools import product
from random import Random
from math import prod


def vector_sum(base, factors, vectors):
    return tuple(a+sum(c*v[i] for c, v in zip(factors, vectors))
                 for i, a in enumerate(base))


def tape():
    rng = Random(183002)
    n, gates = 4, 12

    def coefficients(n):
        return tuple(rng.randrange(-2, 3) for _ in range(n))

    price = (1, -2, 0, 1)
    def dot(s):
        return sum(a*b for a, b in zip(s, price))

    checks = tied = 0
    for _ in range(96):
        raw = [coefficients(n) for _ in range(gates)]
        # Put a permanent zero and repeated inputs into the DAG.
        raw[0] = (0,)*n
        raw[2] = raw[1]
        wire = [coefficients(i) for i in range(gates)]
        wire[2] = wire[1]+(0,)
        final = coefficients(gates)
        zero = (0,)*n

        def execute(choice):
            slopes, gaps, bits = [], [], []
            for i in range(gates):
                s = vector_sum(raw[i], wire[i], slopes)
                gaps.append(s)
                bit = choice(i, s)
                bits.append(bit)
                slopes.append(s if bit else zero)
            return bits, gaps, vector_sum(zero, final, slopes)

        bits, gaps, ref = execute(lambda i, s: int(dot(s) > 0))
        for _ in range(24):
            u, _, probe = execute(lambda i, s: rng.randrange(2))
            adj = list(final)
            for i in reversed(range(gates)):
                for j, a in enumerate(wire[i]):
                    adj[j] += a*u[i]*adj[i]
            change = [(u[i]-bits[i])*adj[i] for i in range(gates)]
            strict = [a if dot(s) else 0 for s, a in zip(gaps, change)]
            assert vector_sum(ref, change, gaps) == probe
            assert dot(vector_sum(ref, strict, gaps)) == dot(probe)
            tied += sum(not dot(s) for s in gaps)
            checks += 1
    print("formal branch differences", checks, "tied slots", tied)


def masks():
    p, m = 4, 2
    words = range(1 << m)
    actions = list(product([0, 1], words))
    rng = Random(219)
    patterns = []
    for _ in range(16):
        panel = []
        for _ in range(p):
            cells = {(x, y) for x in words for y in words if rng.randrange(4) == 0}
            panel.append({(side, xy[side]) for xy in cells for side in [0, 1]})
        patterns.append(panel)
    seen = 0
    for panel in patterns:
        total = 0
        moment = 0
        for q in product(actions, repeat=p):
            hits = sum(x in s for x, s in zip(q, panel))
            total += hits
            moment += 2**(p-hits)
            seen += 1
        probs = [Fraction(len(s), len(actions)) for s in panel]
        assert total == len(actions)**p * sum(probs)
        assert moment == (2*len(actions))**p * prod(1-r/2 for r in probs)
    print("panel and test pairs", seen)


def box():
    # The common strict reference is s=-1, t=-2, the canonical dummy price t=2.
    n = 6
    tests = repeated = 0
    for s, t in product(range(-5, 6), repeat=2):
        a = max(s-t, 0)
        assert max(t+a, 0)+max(s-a, 0)-max(t, 0) == max(s, 0)
    for x in product((0, 1), repeat=n):
        for s in product((-3, 5), repeat=n):
            for t in (-7, 0, 11):
                rich = -n*t
                rest = 0
                for i in range(n):
                    rich += -(1-x[i])*(s[i]-t)+s[i]
                    rest += x[i]*t
                assert rich == sum(v*(w-t) for v, w in zip(x, s))
                assert rich+rest == sum(v*w for v, w in zip(x, s))
                assert sum((v+1)*w for v, w in zip(x, s))-sum(s) == rich+rest
                tests += 1
                repeated += int(sum(x) == 0)
    print("sorter prices", 121, "box directions", tests, "zero words", repeated)


if __name__ == "__main__":
    tape()
    masks()
    box()
