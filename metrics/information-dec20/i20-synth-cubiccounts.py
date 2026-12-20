"""Exact counts and contrasts for the cubic population examples."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def three(m,t):
    return -10*m*sum(x*(x-1) for x in t)+prod(t)


def two(m,t,s):
    return (-10+s)*t*t-10*m*m*s*(s-1)


cube = tuple(product((0,1),repeat=3))


def check_rows():
    count = 0
    for m in range(4,35,2):
        rg = range(-m//2,m//2+1)
        for t in product(rg, repeat=3):
            f = three(m,t)
            if t not in cube:
                assert f <= -16*m
            box = [three(m,[a+b for a,b in zip(t,u)]) for u in cube]
            assert sum((-1)**sum(u)*x for u,x in zip(cube,box)) == -1
            count += 1
        for t in range(-m,m+1):
            for s in rg:
                if s not in (0,1):
                    assert two(m,t,s) <= -18*m*m
                contrast = sum((-1)**(a+b+c)*two(m,t+a+b,s+c) for a,b,c in cube)
                assert contrast == -2
        for t in cube:
            for k in cube:
                row = [three(m,[v+a-b for v,a,b in zip(t,u,k)]) for u in cube]
                if t == k:
                    assert row == [prod(u) for u in cube]
                else:
                    assert min(row) <= -16*m and row[cube.index(k)] >= 0
    return count


def matching(m):
    # Independent uniform subsets of positions that match each target bit.
    for t in cube:
        sizes = [m//2+i for i in t]
        ways = Counter()
        for h in range(m+1):
            pair = comb(sizes[0],h)*comb(m-sizes[0],sizes[1]-h) if h<=sizes[1] else 0
            if not pair:
                continue
            for j in range(min(h,sizes[2])+1):
                ways[j] += pair*comb(h,j)*comb(m-h,sizes[2]-j)
        total = sum(ways.values())
        assert total == prod(comb(m,i) for i in sizes[1:])
        mean = F(sum(j*v for j,v in ways.items()),total)
        var = sum((j-mean)**2*v for j,v in ways.items())/total
        assert mean == F(prod(sizes),m**2) and mean>=F(m,8)
        assert var <= mean
        if not any(t):
            print("m",m,"matched fraction",float(mean/m),"variance",round(float(var),6))


def quartic():
    assert [sum((-1)**sum(u)*(-(sum(u)-k)**4) for u in cube)
            for k in range(4)] == [36,12,-12,-36]


if __name__ == "__main__":
    print(check_rows(),"three-population shifts")
    for n in (4,8,32,128):
        matching(n)
    quartic()
    print("32 matching laws and 4 quartic controls")
