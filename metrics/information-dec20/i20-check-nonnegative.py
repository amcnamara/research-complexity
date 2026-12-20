"""Exact count representation and incompatible-cut controls, standard Python."""
from fractions import Fraction as F
from itertools import product
from math import prod


def pairing():
    f = [(1, 0, 0), (0, 1, 0), (F(1, 3), 0, F(2, 3)),
         (F(1, 2**80), F(1, 5), F(4, 5)-F(1, 2**80))]
    g = f[::-1] + [(F(2, 5), F(3, 5), 0)]
    tests = 0
    for a, b in product(f, g):
        x = 1-sum(u*v for u, v in zip(a, b))
        for k in range(7):
            value = sum(prod(a[i] for i in word) *
                        prod((1-b[i])**word.count(i) for i in range(3))
                        for word in product(range(3), repeat=k))
            assert value == x**k
            tests += 1
    # Check polynomial mass and finite residual against rational target roots.
    coeff = {0: F(0)}
    for n in range(8):
        assert all(c >= 0 for c in coeff.values()) and sum(coeff.values()) <= 1
        for b in (F(0), F(1), F(1, 2), F(1)-F(1, 2**10)):
            x = 2*b-b*b
            approx = sum(c*x**i for i, c in coeff.items())
            assert 0 <= approx <= b and n*(b-approx)**2 <= 2*approx
        nxt = {1: F(1, 2)}
        for (i, ci), (j, cj) in product(coeff.items(), repeat=2):
            nxt[i+j] = nxt.get(i+j, 0) + ci*cj/2
        coeff = nxt
    print(tests, "exact count identities, 8 polynomial depths")


def distance(a, b):
    return sum(abs(a.get(x, 0)-b.get(x, 0)) for x in a.keys() | b.keys())/2


def restrict(p, keys):
    z = sum(p[x] for x in keys)
    return {x: p[x]/z for x in keys}


def incompatible(n=9):
    # Keys name constant words. Each flattening is diagonal in those bases.
    p = {x: F(1, 2**(9*x)) for x in range(1, n)}
    rem = 1-sum(p.values())
    p[0], p[n] = rem*F(9, 25), rem*F(16, 25)
    live, lost, last = set(p), F(0), None
    for t in range(1, n):
        fit = restrict(p, set(p)-{t})
        assert len(fit) == n and distance(p, fit) == p[t]
        # A prefix survives the previous space iff its label is still live.
        if last is not None:
            assert last in fit and last not in live
        last = t
        live.intersection_update(fit)
        lost += p[t]
        assert 1-sum(p[x] for x in live) == lost
    assert live == {0, n}
    target = restrict(p, live)
    assert distance(target, p) == lost
    # Dimension n, two reachable basis states. Each row gives (output, new state)
    # amplitudes. Complete unused inputs by reset Kraus maps, one per input.
    state = {(): [F(1)] + [F(0)]*(n-1)}
    for j in range(n):
        rows = [{(0, 0): F(3, 5), (n, 1): F(4, 5)}] if j == 0 else [
            {(0, 0): F(1)}, {(n, int(j+1 < n)): F(1)}]
        for i, r in enumerate(rows):
            for k, s in enumerate(rows):
                assert sum(a*s.get(x, 0) for x, a in r.items()) == int(i == k)
        out = {}
        for prefix, vec in state.items():
            assert not any(vec[len(rows):])
            for amp, row in zip(vec, rows):
                if amp:
                    for (letter, index), z in row.items():
                        key = prefix+(letter,)
                        out.setdefault(key, [F(0)]*n)[index] += z*amp
        state = out
    assert {w: sum(a*a for a in vec) for w, vec in state.items()} == {
        (x,)*n: px for x, px in target.items()}
    print(n-1, "incompatible cuts, exact TV = squared residual =", lost)


if __name__ == "__main__":
    pairing()
    incompatible()
