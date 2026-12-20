"""Exact bit-flow and approximate reconstruction checks. Odds use log base two."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict

states = list(product((0,1),repeat=9))


def parity(x):
    return (-1)**sum(x)


def pin(x,i,b):
    return x[:i]+(b,)+x[i+1:]


def score(x,phase):
    a,b,c = (parity(x[j:j+3]) for j in (0,3,6))
    return a+b+c+phase*a*b*c+x[0]*x[3]-x[1]*x[6]


def check(phase):
    g={x:score(x,phase) for x in states}
    mass={x:F(2)**v for x,v in g.items()}
    s=min(mass[x]/sum(mass[x[:i]+a+x[i+3:]] for a in product((0,1),repeat=3))
          for x in states for i in (0,3,6))
    tests=bad=0
    for i in (0,3,6):
        h={x:sum((-1)**(u+v)*g[pin(pin(x,i,u),i+1,v)]
                 for u,v in product((0,1),repeat=2)) for x in states}
        signs={}
        for x in states:
            delta=h[pin(x,i+2,0)]-h[pin(x,i+2,1)]
            assert abs(delta)>=8
            signs[x]=1 if delta>0 else -1
        other=[j for j in (2,5,8) if j!=i+2]
        for mask in product((0,1),repeat=2):
            pins=[j for j in range(9) if j%3!=2]+[j for j,b in zip(other,mask) if b]
            cells=defaultdict(list)
            for x in states:
                cells[tuple(x[j] for j in pins)].append(x)
            for cell in cells.values():
                sigma=1 if sum(mass[x]*signs[x] for x in cell)>=0 else -1
                err=sum(mass[x] for x in cell if signs[x]!=sigma)
                assert 2*err<=sum(mass[x] for x in cell)
                e=1  # once the mixed odds are oriented, bit zero is higher
                assert sum(mass[x] for x in cell if x[i+2]==e)>=s*sum(mass[x] for x in cell)
                for corrupt in (False,True):
                    def wrong(x):
                        return corrupt and sum(x)%4==0
                    def test(x):
                        return s**(24-sigma*(0 if wrong(x) else h[x]))
                    pos=sum(mass[x]*test(x) for x in cell)
                    low=sum(mass[x]*test(x) for x in cell if x[i+2]==e)
                    error=sum(mass[x] for x in cell if wrong(x))
                    assert low<=s*s*pos+err+(1+1/s)*error
                    for x in cell:
                        y=pin(x,i+2,1-x[i+2])
                        if signs[x]!=sigma or wrong(x) or wrong(y):
                            bad+=1
                        elif x[i+2]==e:
                            assert mass[x]*test(x)<=s*s*mass[y]*test(y)
                        tests+=1
    return tests,bad


if __name__=='__main__':
    print("fixed and changing signs",check(0),check(2))


def count_transport():
    # Binary-log heights. The proposal keeps only count zero modulo five.
    # Exercise every transport, including those leaving the proposal.
    words=list(product((0,1),repeat=3))
    zero=words[0]
    def delta(t):
        return 2*t[0]-t[1]+t[2]
    def count(x):
        return (delta(x[:3])+sum(x[3:]))%5
    def ref(x):
        return F(2)**(x[0]*x[2]-x[1]+x[5]*x[7])
    heights={x:score(x,2) for x in states}
    def mean(z):
        xs=[x for x in states if count(x)==z]
        return sum(ref(x)*heights[x] for x in xs)/sum(map(ref,xs))
    potential=[mean(z) for z in range(5)]
    D=[sum(parity(t)*potential[(z+delta(t))%5] for t in words if t[2]==0)
       for z in range(5)]
    changes=null=boundary=0
    for z in range(5):
        assert D[z]-D[(z+1)%5]==sum(parity(t)*potential[(z+delta(t))%5] for t in words)
        for t in words:
            z1=(z+delta(t))%5
            source=[x for x in states if x[:3]==zero and count(x)==z]
            target=[x for x in states if x[:3]==t and count(x)==z1]
            assert [t+x[3:] for x in source]==target
            for x,y in zip(source,target):
                assert ref(y)==ref(x)*F(2)**(t[0]*t[2]-t[1])
                jump=abs(heights[x]-heights[y])
                for T in range(1,9):
                    if (abs(heights[x])<=T)!=(abs(heights[y])<=T):
                        assert abs(T-abs(heights[x]))<=jump
                        boundary+=1
                changes+=1
                null+=z1!=0
    assert min(changes,null,boundary)>0
    return changes,null,boundary


if __name__=='__main__':
    print("count shifts, null destinations, threshold crossings",count_transport())
