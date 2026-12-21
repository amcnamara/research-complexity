"""Check the cosine obstruction and its finite diagonal approximants."""
from fractions import Fraction as F
from itertools import product
from math import cos, exp, sqrt, isqrt

count=0
for i,j,k in product(range(1,16),range(1,16),range(1,10)):
    p,q,c=F(i,15),F(j,16),F(k,10)
    tilted=(q+c*p*(1+q**4)/2)/(1+c*p*q)
    assert (tilted-q)/2==c*p*(1-q**2)**2/(4*(1+c*p*q))>0
    count+=1

def mean_summands(n,v):
    h=isqrt(n)
    a=sqrt((1-v)/h)
    b=sqrt(v/(n-h))
    # Statistic is a H + b D, test is cos(b D) for signed sums H,D.
    p,q=cos(a)**h,cos(b)**(n-h)
    q2=cos(2*b)**(n-h)
    return p,q,q2,(q+p*(1+q2)/4)/(1+p*q/2)

finite=0
for n in range(3,13):
    for v in (.125,.25,.5,1.):
        h=isqrt(n)
        mass=test=0
        for z in product([-1,1],repeat=n):
            r=sqrt(v/(n-h))*sum(z[h:])
            w=1+.5*cos(sqrt((1-v)/h)*sum(z[:h])+r)
            mass+=w
            test+=w*cos(r)
            finite+=1
        assert abs(test/mass-mean_summands(n,v)[3])<2e-12

runs=0
for v in (.125,.25,.5,1.):
    p=exp(-(1-v)/2)
    q=exp(-v/2)
    gap=p*(1-q*q)**2/(8*(1+.5*p*q))
    for j in range(3,13):
        n=4**j
        _,base,_,u=mean_summands(n,v)
        approx=(u-base)/2
        assert approx>0 and abs(gap-approx)<1/sqrt(n)
        runs+=1
    print(v,gap,approx)
print("exact identities",count,"signed inputs",finite,"scales",runs)
