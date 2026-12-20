"""Two input words, one rate cap. Rational gap and entropy controls."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2

A = range(3)
pairs = list(product(A,repeat=2))
xrows = [[F(i,18) for i in r] for r in [(0,0,18),(0,12,6),(5,8,5)]]
yrows = xrows[:2] + [[F(1,3)]*3]
center = [F(i,18) for i in (0,0,1,0,1,3,1,3,9)]
alpha = F(1,10000)
eta = F(1,10**7)
beta = F(1,10**12)
e = F(1,2)-F(5,10**6)


def tv(p,q):
    return sum(max(0,a-b) for a,b in zip(p,q))


def gap():
    margin = [sum(center[j::3]) for j in A]
    assert max(tv(margin,row) for row in yrows)==F(4,9)
    for h in (F(0),eta):
        xlaw = [[(1-h)*a+h/3 for a in row] for row in xrows]
        ylaw = [[(1-h)*a+h/3 for a in row] for row in yrows]

        def target(i,j,k):
            return [xlaw[i][a]*ylaw[j if a==1 else k][b] for a,b in pairs]
        def classify(i,j,k,t,adaptive):
            def guess(a,b):
                g = {(2,2):0,(1,2):1,(2,1):2}.get((a,b),3)
                return (0,1,1,2)[g] if adaptive else g
            return sum(p for (a,b),p in zip(pairs,target(i,j,k)) if guess(a,b)==t)

        fixed = [classify(i,j,j,t,False)
                 for t,(i,j) in enumerate([(0,0),(1,0),(0,1),(2,2)])]
        adaptive = [classify(i,j,k,t,True)
                    for t,(i,j,k) in enumerate([(0,0,0),(1,0,1),(2,1,2)])]
        if not h:
            assert fixed == [1]+[F(2,3)]*3
            assert adaptive == [1,F(8,9),F(2,3)]
            print("fixed errors x 108", [int(108*tv(center,target(i,j,j))) for i,j in pairs])
            assert max(tv(center,target(i,j,j)) for i,j in pairs) == F(1,2)
        d = (sum(fixed)-1)/4-e
        s = (sum(adaptive)-1)/3-e
        assert d>0 and 2*d*d>4*beta
        assert s>0 and s*s-4*beta>F(1,3000)
        code = [[(1-alpha)*p+alpha*xrows[i][a]*margin[b]
                 for (a,b),p in zip(pairs,center)] for i in A]
        worst = max(tv(code[i],target(i,j,j)) for i,j in pairs)
        assert worst<e
        print("target perturbation",h,"fixed code error",worst,"advantages",d,s)


def entropy(counts):
    z = sum(counts.values())
    return sum(p/z*log2(z/p) for p in counts.values())


def budget():
    # Two sites per block, fair states. Observation 0 stays zero.
    # In block r, state 1 survives with chance (r+1)/3.
    # A parity bit and independent tape bit are shared across words.
    classes = defaultdict(Counter)
    for bits in product(range(2),repeat=9):
        x, y, tape = bits[:4],bits[4:8],bits[8]
        weight = F(1,32)
        for i,(a,b) in enumerate(zip(x,y)):
            chance = F(a*(1+i//2),3)
            weight *= chance if b else 1-chance
        if not weight:
            continue
        msg = (sum(x)+tape)%2
        v = tuple(y[(i+2)%4] ^ msg ^ (tape*i%2) for i in range(4))
        key = tuple(tuple(sorted(zip(x[i:i+2],v[i:i+2]))) for i in (0,2))
        classes[key][(x,y,msg,tape)] += weight
    assert sum(sum(law.values()) for law in classes.values())==1
    for law in classes.values():
        tilt = -log2(sum(law.values()))
        joint, obs = Counter(), Counter()
        cross = F()
        cost = 0.
        residual = 0.
        for r in range(2):
            xy, y0, xu, u = (Counter() for _ in range(4))
            for (x,y,msg,tape),p in law.items():
                if r==0:
                    joint[x,y,msg,tape]+=p
                    obs[y,msg,tape]+=p
                for i in range(2*r,2*r+2):
                    a,b = x[i],y[i]
                    key = (msg,tape,y[2-2*r:4-2*r],i,x[2*r:i],y[i:2*r+2])
                    xy[a,b]+=p
                    y0[b]+=p
                    xu[a,key]+=p
                    u[key]+=p
                    post = 1 if b else (F(2-r,5-r) if a else F(3,5-r))
                    cross += p*(-log2(post))
            cond = entropy(xu)-entropy(u)
            residual += 2*cond
            cost += 2*(entropy(xy)-entropy(y0)-cond)
        charge = cross/sum(law.values())-(entropy(joint)-entropy(obs))
        assert entropy(joint)-entropy(obs)<=residual+1e-10
        assert cost<=charge+1e-10 and charge<=tilt+1+1e-10
    print("joint tilts",len(classes),"underlying records",sum(map(len,classes.values())))


if __name__=="__main__":
    gap()
    budget()
