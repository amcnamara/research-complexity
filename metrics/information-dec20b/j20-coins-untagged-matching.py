"""Greedy matching controls, independent image Gram, and the two-site panel."""
from itertools import combinations, product
from functools import lru_cache
from math import prod
from fractions import Fraction as F


def peel(n,d,seed):
    edges = list(combinations(range(n),d))
    masks = {e:sum(1<<i for i in e) for e in edges}
    a = {e:((seed+3)*(j+4)**2+7*j+seed)%21-10 for j,e in enumerate(edges)}
    total = sum(v*v for v in a.values())
    used = set()
    prev = set()
    first = 0
    tests = 0
    for k in range(1,13):
        @lru_cache(None)
        def optimum(mask):
            choices = [(0,())]
            for e,b in masks.items():
                if e in used or mask&b!=b or not a[e]:
                    continue
                w,es = optimum(mask^b)
                choices.append((w+abs(a[e]),(e,)+es))
            return max(choices)
        w, chosen = optimum((1<<n)-1)
        if k==1:
            first = w
        assert (k-1)*w*w <= total*n
        assert w*w <= n*sum(a[e]**2 for e in chosen)
        used.update(chosen)
        retained = {e for e in used if abs(a[e])<=k}
        assert prev<=retained and all(sum(i in e for e in retained)<=k for i in range(n))
        assert k*(first-sum(abs(a[e]) for e in retained))<=total
        tests += 1
        prev = retained
    return tests


def images(d):
    edges = list(product(range(2),repeat=d))
    A = [{e:((sum((i+1)*v for i,v in enumerate(e))+s)**2+3*s)%7-3
          for e in edges} for s in range(5)]
    def evaluate(a,z):
        return [sum(a[e]*prod(z[2*i+e[i+1]] for i in range(d-1)) for e in edges if e[0]==j)
                for j in range(2)]
    for a,b in product(A,repeat=2):
        total = 0
        for z in product((-1,1),repeat=2*(d-1)):
            u,v = evaluate(a,z),evaluate(b,z)
            total += sum(x*y for x,y in zip(u,v))
        assert total==4**(d-1)*sum(a[e]*b[e] for e in edges)
    return len(A)**2*4**(d-1)


def panel(n):
    def sign(t):
        return (t>0)-(t<0)
    def row(z):
        p = prod(F(3 if a==1 else 1,4) for a in z)
        main = sum(z[i]-z[i+1] for i in range(2,n,2))
        g = F(sign(z[0]-z[1])*sign(main),2)
        return p*g,main,sign(z[0]-z[1])
    cells = 0
    test = 0
    coeff = {e:F(0) for k in range(n-1) for e in combinations(range(2,n),k)}
    for z in product((-1,1),repeat=n):
        v,w,s = row(z)
        test += v*w*s
        for e in coeff:
            coeff[e] += v*prod(2*z[i]-1 for i in e)
            cells+=1
    assert test>0 and not any(coeff.values())
    return cells


if __name__=='__main__':
    print('matching rounds',sum(peel(9,d,s) for d in range(2,6) for s in range(15)))
    print('projected inner products',sum(images(d) for d in range(2,6)))
    print('outside coefficients',sum(panel(n) for n in (4,6,8,10)))
