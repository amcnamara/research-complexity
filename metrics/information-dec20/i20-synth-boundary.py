"""Finite controls for ordered entropy loss. Python 3.13, standard library."""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import comb, prod
from pathlib import Path
from runpy import run_path


def expander():
    # Exact union bounds for all balanced prefixes at several sizes.
    for n in (64, 96, 128, 256, 512, 1024):
        total = F(0)
        for k in range((n+2)//3, n//2+1):
            bad = sum(comb(k,l)*comb(n-k,l) for l in range(n//64+1))
            total += F(bad**2, comb(n,k))
        assert total < 1
    # Each oriented edge has distinct incidence coordinates (including a loop).
    maps = [(1,2,3,4,5,0), (0,3,5,1,2,4)]
    edges = [((i,2*h),(p[i],2*h+1)) for h,p in enumerate(maps) for i in range(6)]
    assert len(set(sum(([x,y] for x,y in edges),[]))) == 24
    minimum = {}
    for order in permutations(range(6)):
        for size in (1,2,3):
            group = {i: order.index(i)//size for i in order}
            left = {i for i in order if group[i] < (6//size+2)//3}
            outgoing = sum(x in left and y not in left for (x,_),(y,_) in edges)
            assert outgoing > 0
            intact = sum(group[x] == group[y] for (x,_),(y,_) in edges)
            cut = len(edges)-intact
            assert cut >= outgoing
            # Four per-edge equiprobable weights after scaling. No history label.
            masses = [cut,cut,2*cut]
            assert sum(masses) == 4*cut
            assert F(2*masses[1]+masses[2], sum(masses[1:])) == F(4,3)
            minimum[size] = min(minimum.get(size,12),cut)
    print("6 union bounds, 2160 ordered partitions, minimum split edges", minimum)


def matchings(coords):
    if not coords:
        yield ()
        return
    i, *other = coords
    for rest in matchings(other):
        for s in (-1,0,1):
            yield ((i,i,s),)+rest
    for j in other:
        for rest in matchings([k for k in other if k != j]):
            for s in (-1,1):
                yield ((i,j,s),)+rest


def posteriors():
    # Enumerate mixed block shapes and reconstruct directly from the sign law.
    seq = list(product((-1,1),repeat=4))
    seen = set()
    for matching in matchings(range(4)):
        probs = tuple(prod(5+t*x[i]*(x[j] if i != j else 1) for i,j,t in matching)
                      for x in seq)
        assert min(probs) > 0
        z = sum(probs)
        row = tuple(F(v,z) for v in probs)
        assert row not in seen
        seen.add(row)
        mu = [sum(x[i]*v for x,v in zip(seq,row)) for i in range(4)]
        pairs = set()
        for i,j in combinations(range(4),2):
            cov = sum(x[i]*x[j]*v for x,v in zip(seq,row))-mu[i]*mu[j]
            if cov:
                pairs.add((i,j,5*cov))
        singleton = {(i,i,5*mu[i]) for i in range(4)
                     if not any(i in (a,b) for a,b,_ in pairs)}
        assert pairs | singleton == set(matching)
    print(len(seen), "posterior shapes recovered")


def costs():
    src = run_path(str(Path(__file__).with_name("i20-coins-seed-region.py")))
    w, delta, theta, H = [src[k] for k in ("w","delta","theta","H")]
    grouped = src["pair"]()*F(1,2)
    split = H(w)*F(1,4)+sum(H(w-F(4,3)*t*delta)*F(3,8)*(1+t*theta)
                           for t in (-1,1))
    loss = (grouped-split).bits()
    assert loss.lo > F(48,10000)
    print("per incidence loss",float(loss.lo), "whole lower",float(loss.lo/32))


if __name__ == "__main__":
    expander()
    posteriors()
    costs()
