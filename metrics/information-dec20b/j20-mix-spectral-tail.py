"""Exact-rational checks for mixed spectra and removal of recorded modes."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

# Every entry below is a squared singular value with a multiplicity.
def deficit(spec,n,b2):
    return sum(mass*cnt for mass,cnt in spec if n*mass<=b2)

def check(spec,n):
    assert sum(mass*cnt for mass,cnt in spec)==1
    J=max(1,n.bit_length()//9)
    charge=[]
    for j in range(J,2*J):
        t2=4**j
        r=sum(cnt for mass,cnt in spec if n*mass>t2)
        charge.append(F(t2*r,n))
    assert sum(charge)<=F(4,3) and min(charge)<=F(4,3*J)

for j in range(2,84):
    n=2**(2*j)
    k=isqrt(n)
    a=[(F(1,k),k),(F(0),n-k)]
    b=[(F(1,k),k//2),(F(1,2*n-k),n-k//2)]
    assert max(a)[0]==max(b)[0]==F(1,k)
    assert deficit(a,n,1)==0 and deficit(b,n,1)==F(1,2)
    c=[(F(1,j*2**i),2**i) for i in range(j)]
    c.append((F(0),n-sum(cnt for _,cnt in c)))
    for spec in (a,b,c):
        check(spec,n)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def round_opts(u,step):
    a=u//step*step
    f=(u-a)/step
    return [(a,1-f),(a+step,f)]

# Test both directions of a dense rank-one cross term on nontrivial cuts.
s=F(1,3)
u=(1,-2,2,0,0,0)
v=(0,0,0,2,2,-1)
# W_C = (uv^T+vu^T)/9 has two unit singular values.
assert dot(u,u)==dot(v,v)==9 and dot(u,v)==0
words=list(product([-1,1],repeat=6))
count=0
for z,zp in product(words,repeat=2):
    x=[(i+j)//2 for i,j in zip(z,zp)]
    y=[(i-j)//2 for i,j in zip(z,zp)]
    assert all(a*b==0 for a,b in zip(x,y))
    for w in (u,v):
        assert 2*(dot(w,x)**2+dot(w,y)**2)==dot(w,z)**2+dot(w,zp)**2
    left=[dot(w,x)*s for w in (u,v)]
    right=[dot(w,y)*s for w in (v,u)]
    value=dot(left,right)
    assert value*18==dot(u,z)*dot(v,z)-dot(u,zp)*dot(v,zp)
    delta=F(2,5)
    mean=var=0
    for (a,p),(b,q) in product(*(round_opts(t,delta) for t in left)):
        err=dot([a,b],right)-value
        mean+=p*q*err
        var+=p*q*err**2
        count+=1
    assert mean==0 and var<=delta**2*dot(right,right)/4

# Any independent centered unit variance perturbations give the same error.
# Use a dense two by two truncation whose singular frames are rational.
trials=0
for sigma in (F(1,100),F(1,2),F(1)):
    err=0
    for a,b,c,d,g,h in product([-1,1],repeat=6):
        x1,x2=F(3*a+4*b,5),F(-4*a+3*b,5)
        y1,y2=F(4*c-3*d,5),F(3*c+4*d,5)
        full=F(4,5)*x1*y1+F(3,5)*x2*y2
        noisy=F(4,5)*(x1+sigma*g)*(y1+sigma*h)
        err+=(full-noisy)**2
        trials+=1
    assert err/64==F(9,25)+F(16,25)*(2*sigma**2+sigma**4)
print("spectra",3*82,"replica pairs",len(words)**2,"rounding outcomes",count,"noise",trials)
