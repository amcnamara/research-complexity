"""Finite diagnostics for matched priors and the projection and repair transfer."""
from fractions import Fraction as F
from itertools import product
from math import log
from random import Random

rng = Random(8124)
c = (1, 1, 1, 1, -4)
d = (1, -1, -1, 1, 0)
rho = F(2,5)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def output(v, mat):
    return [dot(v,col) for col in zip(*mat)]

def channel(m):
    u,v = m+1,m-1
    return [[F(a,5*m) for a in row] for row in
        [[u,u,v,v,m],[v,v,u,u,m],[u,v,u,v,m],[v,u,v,u,m],
         [m,u,v,v,u],[u,m,v,v,u]]]

def prior(a):
    return [a/2,a/2,(1-a)/2,(1-a)/2,F(),F()]

def mix(a,p,q):
    return [a*i+(1-a)*j for i,j in zip(p,q)]

def matched(K,e,a,b):
    # delta=e^8, eta=e^3. Use disjoint maximizers as a stress.
    eta = e**3
    v0,v1 = prior(a),prior(b)
    p0 = mix(e**4, [0,0,0,0,1,0], v0)
    p1 = mix(e**4, [0,0,0,0,0,1], v1)
    p = mix(rho,p1,p0)
    baseline = mix(rho,v1,v0)
    target = mix(eta,prior(F(1,2)),v0)
    r = [x-y+z for x,y,z in zip(p,baseline,target)]
    assert sum(r)==1 and min(r[:4])>=eta/8
    assert p[4:]==r[4:] and output(p,K)==output(r,K)
    return r

def projection(K,r,D):
    z = [v/u-1 for v,u in zip(output(r,D),output(r,K))]
    x,y = dot(c,z)/20,dot(d,z)/4
    p = [x*i+y*j for i,j in zip(c,d)]
    factor = max(1,-min(p))
    z1 = [v/factor for v in p]
    assert min(z1)>=-1 and all(dot(k,z1)==0 for k in K[:4])
    return z,z1,factor

def stress(K,r):
    count = 0
    for _ in range(100):
        D = []
        for row in K:
            idx = rng.choice([j for j,x in enumerate(row) if x])
            D.append([F(j==idx) for j in range(5)])
        z,z1,factor = projection(K,r,D)
        count += factor>1
        norm = max(abs(x-y) for x,y in zip(z,z1))
        residual = max(abs(dot(row,z)) for row in K[:4])
        assert norm<=100*residual
    return count

def moment(K,r,e):
    # Use a supported perturbation of the useful column direction.
    w = e**2
    shift = [[k*(v-dot(row,c))*w for k,v in zip(row,c)] for row in K]
    poses = []
    for sign in (-1,1):
        D = [[k+sign*s for k,s in zip(row,tmp)] for row,tmp in zip(K,shift)]
        assert all(sum(row)==1 and min(row)>=0 for row in D)
        z,z1,_ = projection(K,r,D)
        poses.append((D,z1))
    center = mix(F(1,2),poses[0][1],poses[1][1])
    rate = F(1,16)
    repaired = []
    for D,z in poses:
        Z = [u-v for u,v in zip(z,center)]
        mat = [[k*(1+(1-rate)*t) for k,t in zip(row,Z)] for row in K[:4]]
        mat += [mix(rate,row,dr) for row,dr in zip(K[4:],D[4:])]
        assert all(sum(row)==1 and min(row)>=0 for row in mat)
        assert all((not k)==(not v) for row,dr in zip(K,mat) for k,v in zip(row,dr))
        assert min(1+(1-rate)*t for t in Z)>=rate/2
        repaired.append(mat)
    assert K==[mix(F(1,2),x,y) for x,y in zip(*repaired)]

def phi(u,v):
    return u*log(u/v)-u+v if u else v

def curvature():
    count = 0
    for t,k,u,v in product([.5,.25,.01,.001],[.05,.4,1.],
             [0,.1,.5,1.],[.00001,.1,.8,1.]):
        l = 1-t
        assert phi(l*u+t*k,l*v+t*k) <= (l-t*k/2)*phi(u,v)+1e-12
        for y in [t*k/2, .1, .7, .999]:
            d0 = y-l*v-t*k
            assert phi(l*u+t*k,y) <= (l-t*k/4)*phi(u,v)+16*d0*d0/(t*k)**3+1e-12
            count += 1
    return count

def main():
    count = clipped = 0
    for m in [1,2,4]:
        K = channel(m)
        assert all(sorted(k)==sorted(K[0]) for k in K)
        assert all(dot(k,c)==dot(k,d)==0 for k in K[:4])
        assert dot(K[4],c)*dot(K[5],d)!=dot(K[5],c)*dot(K[4],d)
        assert all(output(prior(a),K)==[F(1,5)]*5 for a in (F(0),F(1)))
        for e,a,b in product([F(1,2**k) for k in range(2,7)],
                              [F(0),F(1,4),F(1)], [F(0), F(1,2), F(1)]):
            r = matched(K,e,a,b)
            moment(K,r,e)
            count += 1
            if e==F(1,4) and a!=b:
                clipped += stress(K,r)
    assert clipped
    print('matched pairs',count,'active shrink events',clipped,'curvature',curvature())

if __name__=='__main__':
    main()
