"""Directional calibration. Exact rational checks, standard library only."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def grid(x, s):
    y = s*(x//s)
    t = (x-y)/s
    return [(y, 1-t)] + ([(y+s, t)] if t else [])


def mix(x, y):
    # The second pair is a signed correction after the first flip channel.
    a, b = x
    u, v = y
    return (a-(1-a)*u+a*v, b-(1-b)*v+b*u)


def choices(pair, s):
    a, b = pair
    d = 1-a-b
    draw = [((u, v), p*r) for (u, p), (v, r) in
            product(grid(a/d, s), grid(b/d, s))]
    assert sum(w for uv,w in draw) == 1
    assert sum(w for uv,w in draw if any(uv)) <= 2*(a+b)/s
    assert sum(w*(1+u+v) for (u,v),w in draw) == 1/d
    for j in range(2):
        assert sum(w*mix(pair, uv)[j] for uv,w in draw) == 0
        assert sum(w*mix(pair, uv)[j]**2 for uv,w in draw) <= 2*s*(a+b)
    return draw


def step(p, q):
    out = defaultdict(F)
    for i,a in p.items():
        for j,b in q.items():
            out[i+j] += a*b
    return dict(out)


def bit(y, uv):
    q = uv[y]
    return {y:1+q, 1-y:-q}


def verify_readout(y, strengths):
    n = len(y)
    row = {0:F(1)}
    for t, uv in zip(y, strengths):
        row = step(row, bit(t,uv))
    result = [F(0)]*(n+1)
    total = prod(1+u+v+max(u,v) for u,v in strengths)
    assert total <= prod(1+u+v for u,v in strengths)**2
    mass = F(0)
    for m in product([0,1], repeat=n):
        prob = prod(max(u,v) if j else 1+u+v for j,(u,v) in zip(m, strengths))/total
        mass += prob
        if not prob:
            continue
        sign = (-1)**sum(j*b for j,b in zip(m, y))
        poly = {sum(y):sign/prob}
        for j,(u,v) in zip(m, strengths):
            factor = ({0:(u-v)/2, 1:-u/2, -1:v/2} if j else
                      {0:1+(u+v)/2, 1:-u/2, -1:-v/2})
            poly = step(poly, factor)
        assert sum(map(abs, poly.values())) <= total
        result = [x+prob*poly.get(i,0) for i,x in enumerate(result)]
    assert mass == 1 and result == [row[i] for i in range(n+1)]
    return result


def experiment(rates, s):
    n = len(rates)
    words = list(product([0,1], repeat=n))
    noise = {(x,y):prod(q[a] if a != b else 1-q[a] for q,a,b in zip(rates,x,y))
             for x,y in product(words, repeat=2)}
    avg = {x:[F(0)]*(n+1) for x in words}
    gap = {x:F(0) for x in words}
    count = 0
    for picks in product(*(choices(pair,s) for pair in rates)):
        strengths, probs = zip(*picks)
        rows = {y:verify_readout(y, strengths) for y in words}
        weight = prod(probs)
        for x in words:
            signed = {0:F(1)}
            for t,q,uv in zip(x, rates, strengths):
                e = mix(q,uv)[t]
                signed = step(signed, {t:1-e, 1-t:e})
            for i in range(n+1):
                v = sum(noise[x,y]*rows[y][i] for y in words)
                assert v == signed[i]
                avg[x][i] += v*weight
                gap[x] += abs(v-int(sum(x) == i))*weight
            count += 1
    for x in words:
        assert avg[x] == [int(i == sum(x)) for i in range(n+1)]
        if s <= F(1, 2**24):
            assert gap[x] <= F(1,128)
    return count


if __name__ == "__main__":
    z = F(0)
    # A one-way physical error and an opposite one-way signed inverse.
    assert mix((F(1,3),z), (z,F(1,4))) == (F(5,12), F(-1,4))
    reverse = mix((z,F(-1,4)), (F(-1,3),z))
    assert reverse == (F(1,3), F(-1,6))
    # Ordinary rates in [0,1], including one direction strictly above 1/2.
    counts = 0
    for j in range(2, 81):
        d = F(1,2**j)
        for p in (z, d, F(1,3), 1-d, F(1)):
            for s in (F(1,5), F(1, 2**21*j)):
                choices((p*(1-d), (1-p)*(1-d)), s)
                counts += 1
    print("singular-limit grids", counts)
    arrays = [[(z,F(2,5)), (F(5,7),F(1,11)), (F(1,6),z)],
              [(F(3,11),F(2,11)), (F(1,19),F(12,19)), (F(2,9),F(2,9))],
              [(F(1,10**8),z), (F(1,7),F(599,700)), (z,z)]]
    print("advice/word checks", sum(experiment(a,s) for a in arrays
                                     for s in (F(1,4), F(1,2**24))))
