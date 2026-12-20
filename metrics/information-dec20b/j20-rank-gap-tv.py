"""Small exact transfer controls, plus a complex train diagnostic."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

import numpy as np

blank, sep, reset, left, right = range(5)
g, alpha, delta = 14, F(1, 2**14), F(1, 64)
unit = 12*2**g
# Toy output replacement: 1/100 over five symbols.
a, lam = F(496, 500), F(1, 496)
labels = [(blank, 0)]+list(product(range(1, 5), (0, 1)))


def calls(v):
    # Reset acts independently of the incoming register. Other probabilities
    # really depend on it. All nonreset letters record a new register bit.
    return [(reset, 0, F(1, 3)), (left, 0, F(1+2*v, 6)), (right, 1, F(3-2*v, 6))]


def transition(l, v):
    if l == blank:
        yield blank, 0, 1-alpha, 0
        yield sep, 1, alpha, 0
    else:
        yield blank, 0, F(1, 2), 0
        yield l, v, (1-delta)/2, 0
        if l == sep:
            for z, u, p in calls(v):
                yield z, u, delta*p/2, 1
        else:
            yield sep, v, delta/2, 1


rules = {}
for state in labels:
    rules[state] = []
    for letter, bit, weight, advance in transition(*state):
        assert (unit*weight).denominator == 1
        rules[state].append((letter, bit, int(unit*weight), advance))
    assert sum(r[2] for r in rules[state]) == unit


def warm(start):
    d = {start: 1}
    for _ in range(g):
        new = defaultdict(int)
        for old, mass in d.items():
            for l, v, p, _ in rules[old]:
                new[l, v] += mass*p
        d = new
    assert sum(d.values()) == unit**g
    assert sum(x for (l, _), x in d.items() if l != blank) <= 3*alpha*unit**g
    return d


def control(start, word, L):
    s = len(word)
    pattern = [sep]*L
    B = F(1)
    v = 1
    for x in word:
        _, v, p = next(item for item in calls(v) if item[0] == x)
        B *= p
        pattern += [x]*L + [sep]*L
    n = len(pattern)
    # state records the number of stretches, internal advances and
    # mismatches, capped at the thresholds used in (5) and (6).
    d = {(l, v, 0, 0, 0): x for (l, v), x in warm(start).items()}
    for i, target in enumerate(pattern):
        new = defaultdict(int)
        for (l, v, r, j, m), mass in d.items():
            for z, u, p, adv in rules[l, v]:
                nr = min(2, r+int(z != blank and (i == 0 or l == blank)))
                nj = min(2*s+1, j+adv*int(i > 0))
                nm = min(L, m+int(z != target))
                new[z, u, nr, nj, nm] += mass*p*(496 if z == target else 1)
        d = new
    weights = [0]*5
    for (_, _, r, j, m), mass in d.items():
        if r == 0:
            index = 0
        elif r == 2:
            index = 1
        elif m == L:
            index = 2
        else:
            assert j >= 2*s
            index = 3 if j > 2*s else 4
        weights[index] += mass
    vals = [F(w, unit**(g+n)*248**n) for w in weights]
    assert 6*alpha*n*n <= F(1, 2) and n*delta <= F(1, 2)
    caps = [(2*lam)**n, 72*alpha**2*n**4, 6*alpha*n*n*(2*lam)**L,
            6*alpha*n*n*(n*delta)**(2*s+1)]
    assert all(0 < val <= cap for val, cap in zip(vals, caps))
    assert vals[4] >= B*alpha*delta**(2*s)/2
    return vals[4]/B


def timing():
    count = 0
    for initial in labels:
        for s, L in ((2, 2), (3, 3)):
            coeff = set()
            for tuple0 in product((reset, left, right), repeat=s-1):
                coeff.add(control(initial, (reset,)+tuple0, L))
                count += 1
            assert len(coeff) == 1
    return count


def scales():
    # Upper bound the four relative errors using integers, with
    # log2 n <= e and (2 lambda) <= 1/2. Include the whole code list.
    for k in range(5, 405):
        s = k**7
        L = s**4
        n = (2*s+1)*L
        e = n.bit_length()
        logs = [-n+6*s**3, 7+4*e-2*s**3,
                3+2*e-L+2*s**3, 3+(2*s+3)*e-s**2]
        assert 2+max(logs)+24*s+3 <= -F(s*s, 2)
    return 400


def complex_test():
    rng = np.random.default_rng(42013)

    def mat(r, c):
        return rng.normal(size=(r, c))+1j*rng.normal(size=(r, c))

    def root(x):
        y, v = np.linalg.eigh(x)
        return (v*np.sqrt(np.maximum(y, 0)))@v.conj().T

    count = 0
    for d in (1, 2, 5, 8):
        for nr, nc in ((1, 1), (12, 3), (15, 16)):
            left0, right0 = mat(nr, d), mat(d, nc)
            jl = root(left0.conj().T@left0)
            kr = root(right0@right0.conj().T)
            for _ in range(7):
                factors = [mat(d, d) for _ in range(3)]
                a0 = np.linalg.multi_dot(factors)
                direct = np.linalg.norm(left0@a0@right0)**2
                row = jl.reshape(-1)
                for z in factors+[kr]:
                    row = row@np.kron(np.eye(d), z)
                assert np.isclose(direct, np.linalg.norm(row)**2, rtol=1.e-10)
                count += 1
    return count


if __name__ == "__main__":
    print("exact path sums", timing())
    print("exponent checks", scales())
    print("complex marginalizations", complex_test())
