"""Exact checks for one shared calibration string. Python standard library."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def rounding(q, step):
    d = 1-2*q
    x = q/d
    g = (x//step)*step
    t = (x-g)/step
    vals = [(g, 1-t)] + ([(g+step, t)] if t else [])
    assert sum(y*p for y, p in vals) == x
    assert sum(p for y, p in vals if y) <= 2*q/step
    assert sum(p*(q-d*y)**2 for y, p in vals) <= step*q
    return vals


def poly(a, b):
    z = defaultdict(F)
    for i, u in a.items():
        for j, v in b.items():
            z[i+j] += u*v
    return dict(z)


def histogram(x, rates):
    """Signed count column, including inverses at negative flip rates."""
    row = {0:F(1)}
    for bit, q in zip(x, rates):
        row = poly(row, {bit:1-q, 1-bit:q})
    return [row.get(i, F(0)) for i in range(len(x)+1)]


def parity(y, strengths, masks):
    """Average the actual single parity output over all sampled masks."""
    n = len(y)
    row = [F(0)]*(n+1)
    proxy = prod(1+2*u for u in strengths)
    bound = prod(1+3*u for u in strengths)
    assert bound**2 <= proxy**3
    mass = F(0)
    for mask in masks:
        h = prod(u if s else 1+2*u for s, u in zip(mask, strengths))
        if h == 0:
            continue
        probability = h/bound
        mass += probability
        term = {sum(y): F((-1)**sum(s*t for s, t in zip(mask, y)))}
        for u, s in zip(strengths, mask):
            factor = {-1:u/2, 1:-u/2} if s else {-1:-u/2, 0:1+u, 1:-u/2}
            term = poly(term, factor)
        output = [term.get(i, F(0))/probability for i in range(n+1)]
        assert sum(map(abs, output)) <= bound
        row = [a+probability*b for a, b in zip(row, output)]
    assert mass == 1
    assert row == histogram(y, [-u for u in strengths])
    return row


def test(q, step):
    n = len(q)
    words = list(product(range(2), repeat=n))
    means = {x:[F(0)]*(n+1) for x in words}
    errors = {x:F(0) for x in words}
    cross = defaultdict(F)
    noise = {(x,y):prod(u if a != b else 1-u for u,a,b in zip(q,x,y))
             for x in words for y in words}
    proxy = mass = F(0)
    count = 0
    for sample in product(*(rounding(u, step) for u in q)):
        strengths, weights = zip(*sample)
        weight = prod(weights)
        mass += weight
        proxy += weight*prod(1+2*u for u in strengths)
        signed = [u-(1-2*u)*v for u,v in zip(q, strengths)]
        products = {s:prod(d for d,b in zip(signed,s) if b) for s in words}
        for a,b in product(words, repeat=2):
            cross[a,b] += weight*products[a]*products[b]
        read = {y:parity(y, strengths, words) for y in words}
        for x in words:
            direct = [sum(noise[x,y]*read[y][i] for y in words) for i in range(n+1)]
            assert direct == histogram(x, signed)
            means[x] = [a+weight*b for a,b in zip(means[x], direct)]
            errors[x] += weight*sum(abs(v-int(i == sum(x))) for i,v in enumerate(direct))
            count += 1
    assert mass == 1 and proxy == 1/prod(1-2*u for u in q)
    assert all(x == y or v == 0 for (x,y),v in cross.items())
    for x in words:
        assert means[x] == [int(i == sum(x)) for i in range(n+1)]
        assert errors[x] > 0  # an unbiased average does not eliminate conditional bias
        if step <= F(1, 2**22):
            assert errors[x] <= F(1, 128)
    return count, len(cross)


def stress():
    # Rare events and near-singular contrasts.
    for j in range(3, 101):
        d = F(1,2**j)
        for q in (d, (1-d)/2, (1-d)/3):
            rounding(q, F(1, 2**20*j))
    # Weak diffuse noise. Rounding all rates down to zero costs constant TV.
    n = 4096
    assert (1-F(1,n))**n < F(1,2)
    # Correlated rounding on two identical coordinates gives a biased average.
    q = F(1,10)
    rows = rounding(q, F(1,4))
    drift = sum(p*histogram([0,0], [q-(1-2*q)*y]*2)[2] for y,p in rows)
    assert drift == F(1,100)
    return drift


if __name__ == "__main__":
    arrays = [[F(0), F(1,5), F(2,7), F(4,9)],
              [F(1,11)]*4, [F(1,10**9),F(1,3),F(499,1000)]]
    counts = [test(q, s) for q in arrays for s in [F(1,4), F(1,2**22)]]
    print("advice/word rows and monomial pairs", tuple(map(sum, zip(*counts))))
    print("294 rare-site tests, diffuse all-zero failure and correlated drift", stress())
