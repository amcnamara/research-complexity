"""Small rational checks for amplification at fixed end, and a two-slot test."""
from fractions import Fraction as F
from itertools import product
import pin

def amplified():
    n = 0
    theta = 7
    for length in range(2,9):
        for f in product((-1,2), repeat=length):
            p = []
            for a in f:
                p.append(a+theta*(p[-1] if p else 0))
            for b in (F(1,17), F(3), F(1,65537)):
                for floor in (F(1,1000), F(1,2**25)):
                    r = 1/(b*floor)
                    base = 2*(r+theta+1)
                    alphas = [base**(length-1-i)+int(f[i]>0 and i<length-1)
                              for i in range(length)]
                    coeff = [a-theta*u for a,u in zip(alphas,alphas[1:]+[0])]
                    assert sum(a*v for a,v in zip(alphas,f)) == sum(c*v for c,v in zip(coeff,p))
                    assert coeff[-1] == 1 and min(coeff[:-1])*b*floor >= 1
                    n += 1
    return n

def segment():
    n = 0
    for p in (6*2**i for i in range(5,11)):
        lam = p**9
        d,t = p//3,p//(3*((p//3).bit_length()))
        w = p**3
        mult = (w+t*d-1)//(t*d)
        for M in (1,19,10007):
            G = (1+lam)*M
            gamma = F(1,2*(d+1)*G)
            for mismatch in range(1,d+1):
                for sign in (-1,1):
                    c = mismatch*G + F(sign*M,2)
                    for q in (F(0), F(1,4), F(1,2)):
                        z = gamma*c*(1-q)
                        assert F(1,8*(d+1)) <= z <= F(1,2)
                        assert z*F((1+2*lam)*M,2*mult) >= 1
                        n += 1
    return n

def pair(u):
    # A point base plus the REGISTER segments and the extra segment.
    # The active grid has every mask zero. The added segment has endpoint 0.
    d,m,t = pin.d,pin.m,pin.t
    zero = pin.zero
    g = (zero,)*t
    points = [((g,0),x,y,(0,)*t) for x,y in pin.labels]
    def total(r,q):
        amount = pin.cost(r,*q)
        for a,h,j,w in r:
            if h == 0:
                price = (2-2*(a[0]+a[1])) if j==m else F(1,2)-a[0]-a[1]
                amount += w*(2+2*pin.lam)*max(0,-price)
        return amount
    def coded(ell):
        def single(i):
            return tuple(int(x == i) for x in range(d))
        paths = []
        for k, bits in enumerate(product((0,1),repeat=2)):
            first = bits+(1,ell)
            mid = (zero, single(1-ell)) if k<2 else (single(ell),zero)
            path = (first,)+mid+(single(2),)
            w = {(h,j): 8**((t-1-h)*(m+1)+m-1-j) +
                 ((1 if h == 1 else u) if h in (1,2) and j==0 and k in (0,2) else 0)
                 for h in range(t) for j in range(m+1-(h == t-1))}
            paths.append(pin.row(path,w))
        def data(q):
            old = [total(path[:-1],q) for path in paths]
            c = [total(path,q)-a for path,a in zip(paths,old)]
            return old,c
        table = {q:data(q) for q in points}
        eps = min(c[k]/(2*(old[k]+1)) for old,c in table.values() for k in (0,3))
        def jval(w,c):
            return c[0]-eps*w[0]+c[3]-eps*w[3]+eps*(w[1]+w[2])
        delta = min(c[1]/(2*(jval(w,c)+1)) for w,c in table.values())
        rem = {q:c[1]-delta*jval(w,c) for q,(w,c) in table.items()}
        assert min(rem.values()) > 0
        return eps*delta,rem
    grid = [coded(i) for i in range(2)]
    scale = min(ed/(2*max(rem.values())) for ed,rem in grid)
    gamma = [scale/ed for ed,_ in grid]
    zz = [{q:gamma[ell]*v for q,v in grid[ell][1].items()} for ell in range(2)]
    assert all(0<v<=F(1,2) for z in zz for v in z.values())
    for ell,z in enumerate(zz):
        for i in range(d):
            for j in range(m):
                v = pin.mixed(lambda q:z[q],g,i,j)/(scale*pin.lam)
                if j==0:
                    assert v==int(i==ell)-u*int(i==1-ell)
                elif i!=2 or j!=m-1:
                    assert v==0
    ordinary = 2**20*max(1/x for x in gamma)
    left = [(ordinary,u*ordinary),(u*ordinary,ordinary),(1/gamma[0],0),(0,1/gamma[1])]
    for a,b in left:
        c = min(a,b)
        for q in points:
            x,y = zz[0][q],zz[1][q]
            assert a*x+b*y==c*(x+y)+(a-c)*x+(b-c)*y
    return 2*d*m,len(left)*len(points)

if __name__ == "__main__":
    counts = [pair(1-F(1,2**k)) for k in range(1,7)]
    print("amplified prefixes",amplified(),"unit guards",segment(),
          "pair mixed and products",tuple(map(sum,zip(*counts))))
