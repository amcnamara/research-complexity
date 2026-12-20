"""Endpoint stress test. Four uniform reveals, duplicated row, one tight outsider."""
from fractions import Fraction as F
from itertools import product
from decimal import Decimal as D, getcontext

getcontext().prec = 75
TWO = D(2)
LN = TWO.ln()
K = [[F(int(j==x%4 or j==4),2) for j in range(5)] for x in range(5)]
K.append([F(1,4)]*4+[F(0)])
Q = [F(1,8)]*4+[F(1,2)]
Z = [1]*4+[-1]


def dual_checks():
    count = 0
    for a in (F(0), F(1,3), F(1), F(1,10**40)):
        p = [a/4, F(1,4), F(1,4), F(1,4), (1-a)/4, F(0)]
        assert [sum(px*row[j] for px,row in zip(p,K)) for j in range(5)] == Q
        G = [[(2*px if j<4 and y else F(0)) for j,y in enumerate(row)]
             for px,row in zip(p,K)]
        assert sum(sum(g*y*z for g,y,z in zip(gs,row,Z))
                   for gs,row in zip(G,K)) == 1
        for j in range(5):
            assert sum(gs[j]*row[j] for gs,row in zip(G,K)) == K[5][j]
        for outcomes in product(*[[j for j,v in enumerate(row) if v] for row in K]):
            # Column multipliers from the uniform row mixture may vanish.
            b = [outcomes.count(j)/sum(row[j] for row in K) for j in range(5)]
            lhs = sum(gs[k] for gs,k in zip(G,outcomes))-1
            rhs = sum(sum((g-int(x==5))*(int(k==j)-b[j]*row[j])
                          for j,g in enumerate(gs))
                      for x,(gs,k,row) in enumerate(zip(G,outcomes,K)))
            assert lhs == rhs
            count += 1
    print("exact multiplier controls",count)


def entropy(p):
    return -(p*p.ln()+(1-p)*(1-p).ln())/LN


def check(a):
    u = a**3
    def charge(s, t):
        erasure = (1-s*a)/2
        return (1-t)*(1+s*a-entropy(erasure))+entropy((1-t)*erasure)

    def best(tilt):
        def avg(fn):
            return sum((1-s*tilt)*fn(s) for s in (-1,1))/2

        def deriv(s,t):
            e = (1-s*a)/2
            return entropy(e)-(1+s*a)-e*((1/((1-t)*e)-1).ln()/LN)
        lo,hi = D(0),D(1)
        for _ in range(110):
            t = (lo+hi)/2
            if avg(lambda s:deriv(s,t)) > 0:
                lo = t
            else:
                hi = t
        return avg(lambda s:charge(s,t)),t

    idle,r0 = best(u)
    request,r1 = best(0)
    gain = 1-(idle+request)/2
    cost = entropy((2-u)/4)-(entropy((1-u)/2)+1)/2
    assert abs(gain/a**4-(1/D(2)-1/(8*LN))) < 4*a**2
    assert abs(cost/u**2-1/(8*LN)) < a**2
    assert max(abs(t/a**2-D("0.5")) for t in (r0,r1)) < 6*a**2
    print("a, gain/a^4, price/gain^1.5, outside mass/a^2",
          *(float(v) for v in (a,gain/a**4,cost/gain**D("1.5"),r0/a**2,r1/a**2)))


if __name__ == "__main__":
    dual_checks()
    for i in (3,5,7,9,12,15):
        check(TWO**(-i))
