"""Rational controls on covariance, lattice edits, and the cosine threshold."""
from fractions import Fraction as Q
from itertools import product
from math import comb, cos, exp, pi, sqrt


def covariance():
    funcs = list(product(range(2), repeat=2))
    def b(f, h):
        return (3*f[h]+f[1-h])*Q(1,4)
    count = 0
    for f,g,h in product(funcs, funcs, range(2)):
        x,y = b(f,h), b(g,h)
        paired = ((1-x)*y + x*(1-y))/2
        assert paired == (x*(1-x)+y*(1-y)+(x-y)**2)/2
        count += 1
    vals = []
    for i in range(33):
        for j in range(33-i):
            for k in range(33-i-j):
                w = [Q(z,32) for z in (i,j,k,32-i-j-k)]
                if [sum(t*b(f,h) for t,f in zip(w,funcs)) for h in range(2)] == [Q(3,8),Q(5,8)]:
                    assert w[1]-w[2] == Q(1,2)
                    vals.append(sum(t*b(f,0)*(1-b(f,0)) for t,f in zip(w,funcs))/8)
    assert min(vals)==Q(6,512)
    return count,len(vals)


def shifts(m):
    # Both hidden rows have m trials, p=3/8. Discarding a failed
    # shift is charged as full mass in the calculation.
    weights = [comb(m,k)*3**k*5**(m-k) for k in range(m+1)]
    failure = 0
    shift = int(sqrt(m))
    for i,j in product(range(m+1),repeat=2):
        a,b = i+shift,j-shift
        if max(a,b)>m or min(a,b)<0:
            failure += weights[i]*weights[j]
        else:
            assert a+b==i+j and (a-b)-(i-j)==2*shift
    return float(Q(failure,8**(2*m)))


def cosine():
    S = Q(15,512)
    V = Q(6,512)
    cond = V*(S-V)/S
    assert S*V/(2*(S-V))==Q(5,512)
    # Rational comparison via the series of log 2.
    lower = sum(2*Q(1,3)**(2*k+1)/(2*k+1) for k in range(5))
    upper = lower + 2*Q(1,3)**11/(1-Q(1,9))
    assert 5*8**2 < 512*lower < 512*upper < 5*9**2
    checks = 0
    for t in (8,9):
        amp = .5*exp(5*t*t/512)
        assert (amp<=1)==(t==8)
        for k in range(-20,21):
            w = k/40
            # Conditional signed mean by quadrature on [-10,10].
            avg = 0
            for i in range(-1000,1001):
                x = i/100
                loc = float((S-V)/S)*w+sqrt(cond)*x
                avg += cos(t*float(S/(S-V))*loc)*exp(-x*x/2)
            assert abs(amp*avg/(100*sqrt(2*pi)) - .5*cos(t*w)) < 1e-12
            checks += 1
    return checks


if __name__ == "__main__":
    print("replica identities and feasible mixtures", covariance())
    print("reserve failures", [shifts(m) for m in (16,64,256)])
    print("conditional sign means", cosine())
