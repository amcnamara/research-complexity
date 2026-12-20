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


def variance_check():
    from itertools import combinations
    trials=0
    for N in range(3,10):
        for rep in range(11):
            b=[F((a*17+rep*(a*a+1))%23-11,11) for a in range(N)]
            total=sum(b)
            ss=sum(x*x for x in b)
            for k in range(1,N+1):
                errors=[sum(sub)*F(N,k)-total for sub in combinations(b,k)]
                assert sum(errors)==0
                var=sum(x*x for x in errors)/len(errors)
                assert var==F(N*(N-k),k*(N-1))*(ss-total**2/N)
                if N+1-k<=(N+1)/2:
                    assert var<=F(4*(N+1-k),N+1)*ss
                trials+=1
    return trials


def shared_mass():
    # Component 0 is a limiting law with zeros. Compare square roots by
    # squaring separately at every positive-posterior section.
    p={x:F(2)**score(x,2) for x in states}
    groups=[{x:F(int(sum(x)==4)) for x in states},
            {x:F(2)**(x[1]*x[7]-x[2]*x[8]) for x in states}]
    def normalize(a):
        den=sum(a.values())
        return {x:v/den for x,v in a.items()}
    p=normalize(p)
    groups=list(map(normalize,groups))
    q={x:(groups[0][x]+groups[1][x])/2 for x in states}
    tested=empty=high=0
    for cut in (3,6,9):
        for prefix in product((0,1),repeat=cut):
            cell=[x for x in states if x[:cut]==prefix]
            A=sum(p[x] for x in cell)
            C=sum(q[x] for x in cell)
            for group in groups:
                weight=sum(group[x] for x in cell)
                if not weight:
                    empty+=1
                    continue
                for x in cell:
                    v=group[x]/weight
                    b=q[x]/C
                    z=v/b
                    for threshold in (F(1),F(3,2),F(3),F(8)):
                        if z>threshold:
                            high+=1
                            continue
                        assert (min(p[x],q[x])*z)**2<=threshold*A*(p[x]/A)*C*v
                        tested+=1
    assert min(tested,empty,high)>0
    return tested,empty,high


if __name__=='__main__':
    print("pin variance",variance_check(),"low, empty, high",shared_mass())


def smooth():
    words=list(product((0,1),repeat=3))
    count=0
    for phase in (0,2):
        for i in (0,3,6):
            for ext in product((0,1),repeat=6):
                A=[score(ext[:i]+t+ext[i:],phase) for t in words]
                gap=sum(parity(t)*x for t,x in zip(words,A))
                signs=[parity(t)*(1 if gap>0 else -1) for t in words]
                B=max(A)-min(A)
                for D in (3,17,1024):
                    def phi(h):
                        if h<=-D:
                            return 0
                        return F((h+D)**2,2*D) if h<=0 else F(D,2)+h
                    for offset in (-2,-10,0,7,D-1,D+1):
                        H=[a-offset for a in A]
                        c=H[0]
                        g=min(1,max(0,F(c+D,D)))
                        assert all(abs(phi(h)-phi(c)-g*(h-c))<=F((h-c)**2,2*D)
                                   for h in H)
                        assert sum(s*phi(h) for s,h in zip(signs,H))>=g*abs(gap)-F(4*B**2,D)
                        count+=1
    return count


if __name__=='__main__':
    print("smoothed height rows",smooth())
