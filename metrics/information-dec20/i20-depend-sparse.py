"""Exact row and tilt checks. The unnormalized logs use base two."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

letters = range(8)
I = range(3)
states = list(product(letters, repeat=3))


def put(x, i, a):
    return x[:i]+(a,)+x[i+1:]


def parity(t):
    return (-1)**t.bit_count()


def proposal(x):
    bits = [(-1)**(t>>i & 1) for t in x for i in I]
    return 10**6 * (sum(bits)+sum(a*b for a,b in combinations(bits,2)))


def target(x, mode):
    a,b,c = map(parity,x)
    # The last two stress local changes beyond the sparse budget.
    return (a+b+c, a*b+c, a*b*c)[mode]


def cap(u,A):
    return A*u/(A+u)


def k(u,A):
    return u*(A/(A+u))**2


def check(mode):
    f = {x:target(x,mode) for x in states}
    w = {x:F(2)**v for x,v in f.items()}
    z = sum(w.values())

    def mean(arr):
        return sum(v*w[x] for x,v in arr.items())/z

    score, delta = {}, {}
    for x in states:
        for i in I:
            row = [put(x,i,a) for a in letters]
            p = w[x]/sum(w[y] for y in row)
            d = sum(parity(y[i])*f[y] for y in row)
            assert abs(d)==8 and p>=F(1,20)
            score[x,i] = (1 if d>0 else -1)*parity(x[i])/p
            delta[x,i] = abs(d)
    b = max(map(abs,score.values()))
    for t, A in product([F(0),F(1,200),F(1,80)], [F(1), F(16)]):
        assert 4*t*b<=1
        T = {x:prod(1+t*score[x,i] for i in I) for x in states}
        T2 = {x:prod(1+2*t*score[x,i] for i in I) for x in states}
        ratio = (1+2*b*b*t*t)**len(I)
        deriv, approx, err, frozen = {},{},{},{}
        for x in states:
            assert T[x]**2 <= ratio*T2[x]
            assert cap(T[x],A)**2 <= ratio*cap(T2[x],A*A)
            deriv[x]=approx[x]=err[x]=0
            for i in I:
                s = score[x,i]
                base = put(x,i,0)
                U = T[x]/(1+t*s)
                U0 = T[base]/(1+t*score[base,i])
                v = s*U*(A/(A+T[x]))**2
                loss = s*k(U,A)-v
                assert 0<=loss<=12*t*s*s*cap(T[x],A)**2/A
                drift = sum(abs(score[x,j]-score[base,j]) for j in I if j!=i)
                assert abs(k(U,A)-k(U0,A))<=2*A*t*drift
                frozen[x,i] = k(U0,A)
                deriv[x] += v
                approx[x] += s*k(U0,A)
                err[x] += 2*b*A*t*drift+loss
            assert abs(deriv[x]-approx[x])<=err[x]
        assert mean(approx)==0
        if not mode:
            assert mean(deriv)<=0
        for field in [0,1]:
            F0 = {x:f[x]-field*proposal(x)+137 for x in states}
            main = mean({x:v*F0[x] for x,v in approx.items()})
            assert main == mean({x:sum(frozen[x,i]*delta[x,i] for i in I)
                                 for x in states})
            full = mean({x:v*F0[x] for x,v in deriv.items()})
            assert abs(full-main)<=mean({x:v*abs(F0[x]) for x,v in err.items()})


if __name__=="__main__":
    for mode in I:
        check(mode)
    print("18 tilts, 27648 derivative terms, 36 likelihood comparisons")
