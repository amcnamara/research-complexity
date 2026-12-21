"""Finite checks for subsampling exit-node comparisons in private CDF search."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path

base = run_path(str(Path(__file__).with_name("j20-timing-threshold-broadcast.py")))
route, pilot = base["route"], base["pilot"]
rng = Random(612)
q = F(1, 2)


def experiment(w, b, seed):
    X = list(product(range(1 << w), repeat=b))
    weights = [rng.randrange(7) for _ in X]
    if seed < 2:
        weights = [0]*len(X)
        weights[-seed] = 1
    elif seed == 2:
        weights = [1]*len(X)
    else:
        weights[rng.randrange(len(X))] += 50
    p = {x: F(v,sum(weights)) for x,v in zip(X,weights)}
    t = F(1,12)
    tree = pilot(p,b,w,t,True)
    cat = {x:route(x,tree.__contains__) for x in X}
    delta = F(1,16)
    h = set()
    counts = {}
    for u in tree:
        mass = sum(p[x] for x in X if cat[x][0] == u)
        estimate = mass + rng.choice([-1,0,1])*delta
        if estimate > 2*delta:
            h.add(u)
            assert mass > delta
        else:
            assert mass <= 3*delta
        counts[u] = mass
    assert sum(counts.values()) == 1 and len(h)*delta <= 1
    paths = {}
    paths_tested = nonzero = 0
    for x in X:
        v = max((u for u in tree if u == x[:len(u)]),key=len)
        selected = {}
        fixed = F(0)
        for y in X:
            u,a = cat[y]
            j = len(u)
            if u < x[:j] or u == x:
                fixed += p[y]
            elif u == x[:j] and j < b:
                if u in h:
                    fixed += (a < x[j])*p[y]
                elif u != v:
                    assert u+(x[j],) in tree
                    # The reporter only knows the retained child list.
                    children = sorted(z[-1] for z in tree if z[:-1] == u and z)
                    rank = sum(c <= a for c in children)
                    test = (rank <= children.index(x[j]))
                    assert test == (a < x[j])
                    if test:
                        selected[u] = selected.get(u,F(0)) + p[y]
        assert paths.setdefault(v,selected) == selected
        target = sum(p[y] for y in X if y <= x)
        gap = target - fixed - sum(selected.values())
        assert 0 <= gap <= 3*t + 3*delta
    for data in paths.values():
        values = list(data.values())
        obs = [sum(v*b/q for v,b in zip(values,mask))
               for mask in product((0,1), repeat=len(values))]
        expect = sum(values,F(0))
        assert sum(obs)/F(len(obs)) == expect
        var = sum((x-expect)**2 for x in obs)/len(obs)
        assert var == (1-q)/q*sum(v*v for v in values)
        assert var <= 3*delta/q
        paths_tested += len(obs)
        nonzero += bool(expect)
    return len(X),paths_tested,nonzero


def central():
    pairs = 0
    for m in range(8,65):
        H = sum(F(1,j) for j in range(1,m))
        for i in range(m//2+1, m):
            left = sum(F(1,j) for j in range(1,i))
            right = sum(F(1,j) for j in range(1,m-i))
            assert left/H > F(55,100) and right <= H
            # The remaining mass sits at the last letter for both laws.
            for side in (-1,1):
                law = [F(1,abs(x-i))/H if (x-i)*side > 0 else F(0)
                       for x in range(1,m)]
                law.append(1-sum(law))
                cdf = F(0)
                found = False
                for j,atom in enumerate(law,1):
                    if cdf <= F(55,100) and cdf+atom >= F(45,100):
                        assert (j <= i) == (side == -1)
                        found = True
                    cdf += atom
                assert cdf == 1 and found
            pairs += 1
    return pairs


if __name__ == "__main__":
    tests = [experiment(w,b,seed) for (w,b) in ((1,5),(2,3),(3,2))
             for seed in range(20)]
    print("cuts, mask paths, nonzero light paths, median pairs",
          *map(sum,zip(*tests)),central())
