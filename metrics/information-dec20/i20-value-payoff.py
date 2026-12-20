"""Exact two-site controls for the observation replacement argument."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


letters = range(3)
words = list(product(letters, repeat=2))
observations = list(product(range(6), repeat=2))  # 0..2 reveal, 3..5 noisy
weights = {x: 7 if x[0] == x[1] else 1 for x in words}
prior = {x: F(w, sum(weights.values())) for x, w in weights.items()}


def noise(x, y):
    return F(4, 9) if x == y else F(5, 18)


def D(z, y, changed):
    q = F(17, 36) if changed else F(4, 9)
    return 1-2*q if z == y else q


def A(x, y):
    return prod((F(a == b) if b < 3 else noise(a, b-3))/2
                for a, b in zip(x, y))


def B(x, z):
    return prod(F(i != j, 2) for i, j in zip(x, z))


def tag(y):
    return tuple(min(b, 3) for b in y)


def obs_from_z(y, z, changed):
    return prod(D(i, b-3, changed) for i, b in zip(z, y) if b >= 3)


def K(y, z, changed):
    return B_reveal(y, z) * obs_from_z(y, z, changed)


def B_reveal(y, z):
    return prod(F(i != b, 2) for i, b in zip(z, y) if b < 3)


def reference(x, y, z, changed):
    if any(i != b and b < 3 for i, b in zip(x, y)):
        return F(0)
    return prior[x]*B(x, z)*obs_from_z(y, z, changed)/4


def tables():
    checked = 0
    for x, y in product(words, observations):
        for alt in (False, True):
            total = F(0)
            for z in words:
                joint = reference(x, y, z, alt)
                score = prod(1/(2*noise(i, b-3)) for i, b in zip(x, y) if b >= 3)
                expected = prior[x]*A(x, y)*K(y, z, alt)*score
                assert joint == expected * (B(x, z) > 0)
                total += joint
                checked += 1
            if not alt:
                assert total == prior[x]*A(x, y)
        for z in words:
            if y == observations[0]:
                for alt in (False, True):
                    marginal = sum(reference(x, w, z, alt) for w in observations)
                    assert marginal == prior[x]*B(x, z)
    for i, j in product(letters, repeat=2):
        tv = sum(abs(D(i, b, False)-D(j, b, False)) for b in letters)/2
        assert tv == F(i != j, 3)
    assert F(17, 36)-F(4, 9) == F(1, 36)
    assert F(8, 5)**2 > 2
    return checked


def marginal(law, key):
    out = defaultdict(F)
    for row, mass in law.items():
        if mass:
            out[key(*row)] += mass
    return dict(out)


def restore(payoff, L):
    def v(y):
        posterior = {x: prior[x]*A(x, y) for x in words}
        best = max(sum(p*payoff(x, z) for x, p in posterior.items()) for z in words)
        return best/sum(posterior.values())

    accepted = {y for y in observations if L*v(y) < 1}
    assert 0 < len(accepted) < len(observations)
    Q = {}
    for x, y, z in product(words, accepted, words):
        p = reference(x, y, z, False)
        if p and payoff(x, z) >= F(1, 2):
            Q[x, y, z] = p
    mass = sum(Q.values())
    assert mass > 0
    Q = {row: p/mass for row, p in Q.items()}
    S = lambda x, y, z: (x, tag(y), z)
    Y = lambda x, y, z: y
    pre = marginal(Q, S)
    shifted = {(x, y, z): p * obs_from_z(y, z, True)
               for (x, c, z), p in pre.items() for y in observations if tag(y) == c}
    assert marginal(shifted, S) == pre
    source, demand = marginal(shifted, Y), marginal(Q, Y)
    assert source != demand
    supply, remaining = source.copy(), demand.copy()
    # One explicit restoration coupling. No optimality is needed for
    # testing the two marginal identities and support of the result.
    edits = defaultdict(dict)
    pairs = sorted((sum(i != j for i, j in zip(y, w)), y, w)
                   for y, w in product(source, demand) if tag(y) == tag(w))
    for _, y, w in pairs:
        p = min(supply[y], remaining[w])
        if p:
            edits[y][w] = p/source[y]
            supply[y] -= p
            remaining[w] -= p
    assert not any(supply.values()) and not any(remaining.values())
    corrected = defaultdict(F)
    for (x, y, z), p in shifted.items():
        for w, transition in edits[y].items():
            corrected[x, w, z] += p*transition
    assert marginal(corrected, S) == pre
    assert marginal(corrected, Y) == demand
    assert all(y in accepted and payoff(x, z) >= F(1, 2) for x, y, z in corrected)
    return len(Q), len(shifted), len(corrected)


if __name__ == "__main__":
    print("likelihood cells", tables())
    print("validity", restore(lambda x, z: F(B(x, z) > 0), F(5, 4)))
    print("weighted", restore(lambda x, z: F((x[0]+z[1]+2*z[0]) % 5, 4), F(6, 5)))
