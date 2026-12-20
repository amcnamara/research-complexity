"""Signed gauge changes with rational reference masses and dense finite RBMs."""
from fractions import Fraction as F
from itertools import product
from math import prod, exp, expm1, log, log1p, sqrt

eye = (1, 0, 0, 1)


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def gauge(i, reverse=False):
    t = (-1 if reverse else 1) * 10**(5*i)
    return (1, t, 0, 1) if i % 2 else (1, 0, t, 1)


def check():
    rows = []
    choices = [(1, 1, 2), (1, 2, 3), (0, 1, 2), (1, 2**20-1, 2**20),
               (2, 3, 5), (1, 1, 2), (2, 0, 3), (1, 1, 2)]
    for j, (u, v, d) in enumerate(choices):
        a, b = F(u, d), F(v, d)
        raw = [(a, 0, 0, -b), (0, b-1, 1-a, 0)]
        weights = []
        loss = 1.
        for x, y in ((a, b), (1-a, 1-b)):
            m = (x+y)/2
            beta2 = x*y/(m*m)
            loss -= sqrt(x*y)
            weights.append(m/beta2 if beta2 >= F(1,4) else m)
        rot = [mul(gauge(j+1, True), mul(t, gauge(j))) for t in raw]
        rows.append((raw, rot, [w/sum(weights) for w in weights], loss))
    count = 0
    singular = 0
    for i in range(len(rows)):
        for end in range(i+1, len(rows)+1):
            window = rows[i:end]
            moment = 0
            for word in product((0,1), repeat=len(window)):
                x = y = eye
                for (raw, rot, _, _), bit in zip(window, word):
                    x, y = mul(raw[bit], x), mul(rot[bit], y)
                assert mul(gauge(end), mul(y, gauge(i, True))) == x
                w = prod(row[2][bit] for row, bit in zip(window, word))
                moment += sum(v*v for v in x)/w
                singular += x[0]*x[3] == x[1]*x[2]
                count += 1
            assert moment <= 2*prod(1+32*t[3] for t in window)
    return count, singular


def rbm(n):
    # Signed difference vanishes on a diagonal. The absolute law has zeros.
    t = 2**(n//2)
    raw = [abs(x//t - x%t) for x in range(1 << n)]
    p = [v/sum(raw) for v in raw]
    logmass = [log((1-1/128)*v+1/(128*len(p))) for v in p]
    copies = int(-min(logmass))+1
    bias = [log(expm1(2+v/copies)) for v in logmass]
    assert max(abs(bias[v]-3*n*v.bit_count()) for v in range(len(p))) <= 4*n*n
    scores = []
    for v in range(len(p)):
        score = copies*sum(log1p(exp(a-3*n*(x^v).bit_count()))
                           for x, a in enumerate(bias))
        scores.append(score-2*copies)
    assert max(abs(a-b) for a, b in zip(scores, logmass)) <= copies*2**n*exp(3-3*n)+1e-12
    q = list(map(exp, scores))
    err = sum(abs(x-y/sum(q)) for x, y in zip(p, q))/2
    assert err < 1/32
    return err


print("ordered intervals by word, singular:", check())
print("dense control TVs:", [rbm(n) for n in (4, 6, 8, 10)])
