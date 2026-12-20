"""Exact joint-slice tests, including correlated selectors with uniform marginals."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from pathlib import Path
from runpy import run_path

PARENT = run_path(str(Path(__file__).with_name("j20-synth-orbit.py")))
phi = PARENT["phi"]
words = PARENT["slice_words"]


def hits(x, y):
    return tuple((u & v).bit_count() for u, v in zip(x, y))


def check(b, a, d, m):
    masks = list(product(words(b,a),repeat=m))
    hidden = list(product(words(b,d),repeat=m))
    probs = Counter(hits(masks[0],y) for y in hidden)
    families = [
        [int(len(set(x))==1) for x in masks],
        [1+sum((i+1)*v for i,v in enumerate(x)) % 4 for x in masks],
        [int(x==masks[0]) for x in masks]]
    tests = 0
    for weights in families:
        post = [(x,w) for x,w in zip(masks, weights) if w]
        pairs = Counter()
        for x,u in post:
            for y,v in post:
                pairs[hits(x,y)] += u*v
        spectral = [F(0)]*(m+1)
        for k in product(range(min(a,b-a)+1), repeat=m):
            support = sum(i>0 for i in k)
            value = sum(w * prod(phi(b,a,h,j) for h,j in zip(t,k))
                        for t,w in pairs.items())/sum(weights)**2
            assert value >= 0
            spectral[support] = max(spectral[support],value)
        corr = Counter()
        for x,w in post:
            for y in hidden:
                response = (-1)**sum(hits(y,masks[0]))
                corr[hits(x,y)] += w*response
        # Mobius inversion of squared conditional means on product coordinates.
        components = {}
        for S in range(1<<m):
            num = Counter()
            den = Counter()
            for t,count in probs.items():
                key = tuple(t[j] for j in range(m) if S>>j & 1)
                num[key] += corr[t]
                den[key] += count
            partial = sum(F(num[t]**2,w*sum(weights)**2*len(hidden)) for t,w in den.items())
            components[S] = partial-sum(v for T,v in components.items() if T&S==T)
            assert components[S] >= 0
        for s in range(1,m+1):
            observed = sum(v for S,v in components.items() if S.bit_count()>=s)
            assert observed <= max(spectral[s:])
            tests += 1
    return tests


def parity(b):
    total = F(0)
    for a,d in product(range(b+1),repeat=2):
        mean = F(sum((-1)**i*comb(d,i)*comb(b-d,a-i)
                     for i in range(min(a,d)+1)),comb(b,a))
        total += mean**2*comb(b,a)*comb(b,d)
    assert total == (b+1)*2**b


if __name__=="__main__":
    n = sum(check(b,a,d,m) for b in (2,3,4) for a in range(1,b)
            for d in range(b+1) for m in (2,3))
    for b in range(1,37):
        parity(b)
    # At k=16384 and above the large query-block multiplier is absorbed.
    for k in range(16384,32769,256):
        assert (k+1)*(1<<4112) < 1<<(k//2)
    print(n,"joint projection bounds, 36 parity moments, 65 sparse scales")
