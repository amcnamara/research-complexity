"""Exact tests for derivative prediction, weak flags, and balanced directions."""
from fractions import Fraction as F
from itertools import product
from math import prod


def coupling(n):
    words = list(product((-1,1), repeat=n))
    p = {x: F(1,len(words)) for x in words}
    r = {x: [F((4*i+sum((i+j+3)**2*t for j,t in enumerate(x)))%15-7,4)
             for i in range(n)] for x in words}
    s = {x: [min(1,max(-1,u)) for u in r[x]] for x in words}
    def prob(x,z):
        return prod(F(1+t*v,2) for t,v in zip(z,s[x]))
    def mean(z):
        return sum(p[x]*prob(x,z)*s[x][len(z)] for x in words)/sum(p[x]*prob(x,z) for x in words)
    m = {z: mean(z) for i in range(n) for z in product((-1,1), repeat=i)
         if sum(p[x]*prob(x,z) for x in words)}
    a = {t: F(0) for t in words}
    gain = loss = 0
    for x,z in product(words,repeat=2):
        w = p[x]*prob(x,z)
        if not w:
            continue
        b = [F(z[i]-m[z[:i]],2) for i in range(n)]
        for t in words:
            a[t] += w*prod((1+c*v)/2 for c,v in zip(t,b))
        gain += w*sum(v*u for v,u in zip(b,r[x]))
        loss += w*sum((v-m[z[:i]])**2 for i,v in enumerate(s[x]))
    assert a == p and 2*gain >= loss
    return len(words)**2


def flags(n,delta):
    alphabet = (-1,0,1)
    sites = range(n)
    words = list(product(alphabet,repeat=n))
    nu = F(1,3)
    count = 0
    for x in product((-1,1),repeat=n):
        p = [{s:F(1,2) if s==0 else F(2+s*t,8) for s in alphabet} for t in x]
        c = max(sum((nu-row[y])**2/row[y] for y in alphabet) for row in p)
        r = c*delta/(1-delta)
        assert r <= F(1,2)
        g = {y:F((sum((j+2)*x[j]*v for j,v in enumerate(y))**2+prod(1+v for v in y))%13-6,6)
             for y in words}
        for label in (-1,1):
            b = {label:nu,0:-nu,-label:0}
            constant = max(sum(b[y]**2/row[y] for y in alphabet) for row in p)
            def value(i,rows):
                return sum(g[y]*b[y[i]]*prod(rows[j][y[j]] for j in sites if j!=i) for y in words)
            raw = [value(i,p) for i in sites]
            mean = [0]*n
            error = 0
            for bits in product((0,1),repeat=n):
                weight = delta**sum(bits)*(1-delta)**(n-sum(bits))
                rows = [{s:nu if bits[i] else (p[i][s]-delta*nu)/(1-delta) for s in alphabet} for i in sites]
                for i in sites:
                    if bits[i]:
                        u = value(i,rows)
                        mean[i] += weight*u/delta
                        error += weight*(u-raw[i])**2/delta
                        count += 1
            energy = sum(g[y]**2*prod(row[a] for row,a in zip(p,y)) for y in words)
            assert mean==raw and error <= 2*r*constant*energy
    return count


def balanced(n):
    d = (1,-1)*(n//2)
    level = [0]*n
    var = fourth = 0
    for noise in product((-1,1),repeat=n):
        mass = prod(F(2+a,4) for a in noise)
        z = [2*a-1 for a in noise]  # sqrt(3) times centered normalized noise
        u = sum(a*b for a,b in zip(d,z))
        g = F((u>0)-(u<0),2)
        var += mass*u**2
        fourth += mass*u**4
        level = [v+mass*g*a for v,a in zip(level,z)]
    assert all(v==level[0]*a for v,a in zip(level,d))
    assert var == 3*n and fourth <= 3*var**2 and n*level[0]**2/3 >= F(1,12)
    return 2**n


if __name__ == '__main__':
    print('coupling pairs',sum(coupling(n) for n in range(1,6)))
    print('flagged derivatives',sum(flags(n,F(1,k)) for n in range(1,5) for k in (8,23)))
    print('balanced words',sum(balanced(n) for n in range(4,13,2)))
