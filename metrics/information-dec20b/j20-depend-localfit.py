"""Exact conditional checks, with scores in base two."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from math import prod

rng = Random(442)
bits = (0,1)


def weight(a):
    return F(2)**a


def cond(a,b):
    return weight(b)/(weight(a)+weight(b))


def modes(d,r):
    m = d*r
    n = m+1
    def actual(x,c):
        local = sum(prod(x[j:j+d]) for j in range(0,m,d))
        return local + c*(-n+(-1)**sum(x))
    def model(x,c):
        return actual(x,0)+c*n**2
    norm = model_norm = bad = mass1 = target_logits = log_err = 0
    cases = 0
    for x in product(bits,repeat=m):
        for c in bits:
            a,b = actual(x,c),model(x,c)
            w = weight(a)
            norm += w
            model_norm += weight(b)
            mass1 += c*w
            for j in range(n):
                if j==m:
                    y,v = x,1-c
                else:
                    y,v = x[:j]+(1-x[j],)+x[j+1:],c
                u,t = actual(y,v),model(y,v)
                # Both conditionals are for the toggled value.
                bad += w*abs(cond(a,u)-cond(b,t))
                target_logits += w*abs(u-a)
                log_err += w*abs((u-a)-(t-b))
                cases += 1
    assert norm == (2**d+1)**r + mass1
    assert model_norm == (2**d+1)**r*(1+2**(n*n))
    assert mass1/norm <= weight(1-n)
    assert bad/(n*norm) <= F(1,n)+weight(1-n)
    assert target_logits/(n*norm) <= 5
    assert log_err/(n*norm) >= n
    assert weight(n*n)/(1+weight(n*n))-mass1/norm >= 1-weight(1-n)-weight(-n*n)
    print("d",d,"n",n,"mode edge checks",cases)


def paths(d):
    # Distinct regressions, deliberately incompatible at a cross derivative.
    n = d+3
    fields = []
    for j in range(d):
        terms = {frozenset(range(d))-{j}:7}
        for l in range(d-1):
            for c in combinations([v for v in range(n) if v!=j],l):
                terms[frozenset(c)] = rng.randint(-5,5)
        terms[frozenset({(j+1)%d})] = 10*(j+1)
        fields.append(terms)
    assert fields[0][frozenset({1})]!=fields[1].get(frozenset({0}),0)
    table = {}
    for mask in range(1<<n):
        x = [(mask>>j)&1 for j in range(n)]
        value = 0
        for j,t in enumerate(fields):
            y = x[:j]+[0]*(d-j)+x[d:]
            value += x[j]*sum(a*prod(y[v] for v in S) for S,a in t.items())
        table[mask] = value
    for j in range(n):
        for mask in range(1<<n):
            if mask>>j&1:
                table[mask] -= table[mask^(1<<j)]
    assert table[(1<<d)-1]==7
    assert all(not a or (mask.bit_count()<=d and mask%(1<<d)) for mask,a in table.items())
    print("d",d,"path coefficients",len(table))


def deterministic(d):
    for n in (d,2*d,4*d,8*d):
        a = cond(0,-n)
        b = cond(0,1-n)
        assert 0<b-a<weight(1-n)
        assert n*d*weight(-n) <= d


if __name__=="__main__":
    for d in (3,4,5,6):
        paths(d)
        modes(d,2 if d<=4 else 1)
        deterministic(d)
