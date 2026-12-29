"""Transmission schedules and parity on the same six-bank family."""
from itertools import product
from prints import Layout6, bit


def digits():
    tested = 0
    for r in range(2,17):
        for M in range(r*r):
            for s in range(M+1):
                def passes(i):
                    return i <= M and i <= s
                a = sum(passes(r*j) for j in range(1,r))
                b = sum(passes(a*r+j) for j in range(1,r))
                assert a*r+b == s and max(a,b) < r
                assert not passes(s+1)
                tested += 1
    return tested


def parity():
    n,p = 32,4
    family = Layout6(p,n)
    D = tuple(sum(bit(i,j) << i for i in range(n)) for j in range(p))
    pi = tuple(range(n))
    def names(target):
        return tuple((0,sum(bit(x,i) << j for j,x in enumerate(target)) or 16)
                     for i in range(n))
    def guard(word):
        return tuple(word[j-j%2] for j in range(p))
    F = names((0,)+D[:-1])
    unique = 0
    for pattern in product(range(2),repeat=p):
        x = (3,5,7,9)
        y = tuple(z ^ (1-b) for z,b in zip(x,pattern))
        s = (D,x,x,guard(x))
        t = (F,names(guard(y)),names(y),names(y),pi,p)
        ends = family.test(s,t)
        if list(pattern) == sorted(pattern,reverse=True):
            assert len(ends) == 1 and ends[0]%2 == sum(pattern)%2
            unique += 1
    return 1 << p,unique


def arbitrary_order():
    tests = agreement = 0
    for half in range(1,7):
        for flags in product(range(2),repeat=2*half):
            f = (1,1)+flags+(0,)
            changes = {j for j in range(2,len(f)) if f[j-1] != f[j]}
            colours = {j%2 for j in changes}
            left,right = 1,len(f)-1
            while right > left+1:
                j = (left+right)//2
                if f[j]:
                    left = j
                else:
                    right = j
            assert right in changes
            if len(colours) == 1:
                assert colours == {right%2}
                agreement += 1
            tests += 1
    return tests,agreement


if __name__ == "__main__":
    print("two-stage rank tests",digits())
    print("equality patterns, promised prefixes",parity())
    print("flag lists, common-colour lists",arbitrary_order())
