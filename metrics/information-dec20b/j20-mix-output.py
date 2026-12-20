"""Direct tests for the random-start unifilar transfer. Standard library."""

from fractions import Fraction as F
from itertools import product
from math import comb, exp, log, sqrt, fsum


def majority(t, m):
    p = (1+t)/2
    return sum(comb(m, i)*p**i*(1-p)**(m-i) for i in range(m//2+1, m+1))


def guarded(m, t):
    v = majority(t, m)
    return v+t**(2*m), 1-v+t**(2*m)


def gates():
    trials = 0
    for m in (1, 3, 9, 17):
        for k in range(-64, 65):
            t = F(k, 8)
            a, b = guarded(m, t)
            assert min(a, b) >= 0 and a+b == 1+2*t**(2*m)
            assert -7*a-10**20*b <= -5
            if F(1, 8) <= t <= F(1, 2):
                assert float(b) <= exp(-m*float(t)**2/2) + .25**m
            trials += 1
    # Unguarded extrapolation can overwhelm arbitrarily bad discarded scores.
    t = F(2)
    h = majority(t, 5)
    assert -7*h - 10**20*(1-h) > 0
    return trials


def transition(state, x):
    # A cycle and a transposition. Neither the update nor the probabilities
    # are identical for distinct initial states.
    return (state+1) % 3 if x else (1, 0, 2)[state]


def prob(state, j):
    raw = ((0, 1, F(1, 2)), (1, F(1, 7), 0), (F(1, 11), F(2, 3), 1))
    return (1-F(1, 2048))*raw[j % 3][state]+F(1, 4096)


def direct():
    n = 9
    K = log(4096)
    trials = 0
    # For each pair of starting states test the likelihood-ratio moments
    # under the first start. Integrate over the entire word, with adaptive
    # updates and time-dependent Hellinger costs.
    for a, b in product(range(3), repeat=2):
        if a == b:
            continue
        upper, lower, weights = [], [], []
        for word in product(range(2), repeat=n):
            states = (a, b)
            H = 0.0
            A = B = F(1)
            for j, x in enumerate(word):
                p, q = (prob(i, j) for i in states)
                H += 1 - sqrt(p*q) - sqrt((1-p)*(1-q))
                A *= p if x else 1-p
                B *= q if x else 1-q
                states = tuple(transition(i, x) for i in states)
            w = log(A/B)
            weights.append(A)
            upper.append(float(A)*exp(w/K-1152*H))
            lower.append(float(A)*exp(H-w/2))
            trials += 1
        assert sum(weights) == 1
        assert fsum(upper) <= 1+1e-10 and fsum(lower) <= 1+1e-10
    return trials


def thinning():
    trials = 0
    for n in (16, 256, 4096, 65536):
        for k in range(257):
            H = n*(k/256)**4
            prob_none = 1.
            law = {}
            for j in range(n.bit_length()-1, -1, -1):
                miss = exp(-H/(1 << j))
                law[1 << j] = prob_none*(1-miss)
                prob_none *= miss
            law[1] += prob_none
            assert abs(sum(law.values())-1) < 1e-12
            for C in (4, 16, 128):
                tail = sum(v for d, v in law.items() if not (1+H)/C <= d <= C*(1+H))
                assert tail <= 2/C + exp(-C/4) + 1e-12
                trials += 1
    return trials


def bernstein_anchor():
    trials = 0
    for m, B in ((10, 1), (30, 3), (120, 4)):
        vals = [log(1+exp(2*B*(2*i/m-1))) for i in range(m+1)]
        for j in range(-48, 49):
            t = j/16
            p = (1+t)/2
            fit = fsum(comb(m, i)*p**i*(1-p)**(m-i)*v for i, v in enumerate(vals))
            fit -= 2*B/sqrt(m) + max(vals)*t**(2*m)
            truth = log(1+exp(2*B*t))
            assert fit <= truth+1e-10
            if abs(t) <= .5:
                assert truth-fit <= 4*B/sqrt(m)+max(vals)*.25**m+1e-10
            trials += 1
    return trials


if __name__ == "__main__":
    print("exact gates", gates())
    print("word likelihoods", direct())
    print("dyadic controls", thinning())
    print("Bernstein extrapolations", bernstein_anchor())
