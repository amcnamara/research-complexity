"""Exact order tests, including a failed transpose on the older example."""
from fractions import Fraction as F
from itertools import product

A = [(F(5,8),F(3,8)), (F(3,8),F(5,8))]
B = [(F(7,8),F(1,8)), (F(3,8),F(5,8))]
u = (F(1,2),F(1,2))
v = (F(5,8),F(3,8))


def pair(first, second):
    return [[a*b for b in second] for a in first]


def errors(p,q,law):
    for x,r in enumerate(p):
        for z in product(range(len(q)),repeat=len(r)):
            yield x,z,sum(max(0,a*b-law[i][j]) for i,a in enumerate(r)
                          for j,b in enumerate(q[z[i]]))


def older():
    first = [tuple(F(i,18) for i in t) for t in [(0,0,18),(0,12,6),(5,8,5)]]
    second = first[:2]+[(F(1,3),)*3]
    law = [[F(i,18) for i in r] for r in [(0,0,1),(0,1,3),(1,3,9)]]
    for p,q in [(first,second),(second,first)]:
        out = list(errors(p,q,law))
        assert max(t for _,_,t in out)==F(5,9)
        assert max(t for _,z,t in out if len(set(z))==1)==F(1,2)
    print("old center",2*len(out))


def nearest():
    count = 0
    for e in [F(i,1600) for i in range(350,401)]:
        p,q = F(1,8)+e,F(5,8)-e
        for x,r in enumerate([p,q]):
            rows = B[x:x+1]
            for _,_,t in errors(rows,A,pair([1-r,r],u)):
                assert t==e
                count+=1
        for i,j in product(range(17),repeat=2):
            s,t = F(i,16),F(j,16)
            if not (s<=p<=q<=t):
                continue
            slope = (q-p)/(t-s) if t!=s else 0
            intercept = p-slope*s
            assert 0<=intercept<=intercept+slope<=1
            assert intercept+slope*s==p and intercept+slope*t==q
            count+=1
    print("reverse paths and garblings",count)


if __name__ == "__main__":
    older()
    nearest()
    assert max(t for _,_,t in errors(A,B,pair(u,v)))==F(9,32)
    assert max(t for _,_,t in errors(B,A,pair(v,u)))==F(1,4)
    for w in range(2):
        good = sum(A[w][a]*B[a^w][b] for a,b in product(range(2),repeat=2)
                   if (a^b)==w)
        assert good==F(25,32)
    e,g = F(49,200),F(1,1024)
    delta = F(1,4)-e
    cheap = 2*delta**2/(v[0]*v[1])
    low = 2*delta**2 -16*g*g
    high = (F(9,32)-e)**2-16*g*g
    assert 0<low<cheap<F(1,4000)<F(1,800)<high
    print("lower BA, upper BA, lower AB",low,cheap,high)
