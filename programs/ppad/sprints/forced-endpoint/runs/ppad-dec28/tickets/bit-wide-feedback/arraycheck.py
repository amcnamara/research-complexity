"""Exact finite moment tests for two samples and binary or quaternary letters.
All fibres are finite. No random draws or asymptotic inference.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log2


def tv(mu, nu):
    return sum(abs(mu[z]-nu[z]) for z in set(mu) | set(nu))/2


def law(items):
    counts = Counter(items)
    total = counts.total()
    return Counter({x: F(v,total) for x,v in counts.items()})


def independent(marginals):
    out = Counter({(): F(1)})
    for m in marginals:
        out = Counter({k+(x,): p*q for k,p in out.items() for x,q in m.items()})
    return out


def entropy(law):
    return sum(-float(p)*log2(float(p)) for p in law.values() if p)


def moments(rows, given, letters, k):
    n = len(given)
    ids = range(n)
    first = [law(row[i] for row in rows) for i in ids]
    # Four uniform positions with replacement. This includes all coincidences.
    error = F(0)
    for positions in product(ids, repeat=4):
        joint = law(tuple(row[i] for i in positions) for row in rows)
        baseline = independent([first[i] for i in positions])
        error += tv(joint,baseline)
    error *= F(k,n**4)
    shift = len(set(given))
    assert shift & (shift-1) == 0
    goals = tuple(product(range(shift), *([range(letters)]*k)))
    ideal = Counter()
    for i,j in product(ids,repeat=2):
        if i == j:
            continue
        diff = Counter()
        for x,y in product(first[i],first[j]):
            diff[x^y] += first[i][x]*first[j][y]
        for tail,p in independent([diff]*k).items():
            ideal[(given[i]^given[j],)+tail] += p/(n*n)
    mean,second = Counter(),Counter()
    samples = covered = 0
    for selected in product(rows,repeat=k):
        hits = Counter(tuple(x[i]^x[j] for x in (given,)+selected)
                       for i,j in product(ids,repeat=2) if i != j)
        for key,v in hits.items():
            mean[key] += F(v,n*n)
            second[key] += F(v*v,n**4)
        samples += 1
        covered += len(hits) == len(goals)
    assert sum(ideal.values()) == F(n-1,n)
    for target in goals:
        m, q, a = mean[target]/samples,second[target]/samples,ideal[target]
        assert abs(m-a) <= error and abs(q-a*a) <= error
        assert 0 <= q-2*a*m+a*a <= 3*error
    return samples, covered, len(goals)


def telescope(rows, steps):
    n = len(rows[0])
    def h(key):
        return entropy(law(tuple(x[i] for i in key) for x in rows))
    def profile(t):
        return sum(h(ix+(j,))-h(ix)
                   for ix in product(range(n),repeat=t)
                   for j in range(n))/n**(t+1)
    a = [profile(t) for t in range(steps+3)]
    assert all(x+1e-9 >= y for x,y in zip(a,a[1:]))
    shifts = [4*a[t]-sum(a[t:t+4]) for t in range(steps)]
    assert -1e-8 <= min(shifts) and sum(shifts) <= 9*a[0]+1e-8


def overlap():
    # Common baseline 1/4, granularity 1/8.
    laws = [p for p in product(range(9),repeat=4)
            if sum(p) == 8 and sum(max(2-v,0) for v in p) <= 2]
    smallest = min(sum(u[i]*v[i^z] for i in range(4))
                   for u,v,z in product(laws,laws,range(4)))
    assert smallest >= 8
    return len(laws)**2*4,F(smallest,64)


if __name__ == "__main__":
    binary = list(product(range(2),repeat=4))
    even = [w for w in binary if sum(w)%2 == 0]
    quaternary = [w for w in product(range(4),repeat=4)
                  if len(set(w)) == 4]
    for C,q in ((binary,2),(even,2),(quaternary,4)):
        telescope(C,2)
        print("samples, covers, targets", moments(C,(0,0,0,0),q,2))
    # Constants at the first two columns plus three basis columns per prefix.
    rows = [(0,0,1,0,0,1,0,0),(0,0,0,1,0,0,1,0)]
    print("with prefix", moments(rows,(0,0,0,0,1,1,1,1),2,2))
    print("overlap tests, minimum", *overlap())
