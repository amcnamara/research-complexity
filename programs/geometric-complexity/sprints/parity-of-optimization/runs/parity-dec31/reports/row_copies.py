"""Finite checks for the shifted-coordinate estimate, over two fields."""
from itertools import combinations, product
from fractions import Fraction as F


def rank(rows, p):
    bases = {}
    for row in rows:
        v = list(row)
        for i in range(len(v)):
            if v[i] % p:
                c = pow(v[i], -1, p)
                v = [x*c % p for x in v]
                if i not in bases:
                    bases[i] = v
                    break
                v = [(x-y) % p for x,y in zip(v,bases[i])]
    return len(bases)


def shifts(t,b,p):
    # At a current stage the anchor vector lies in the kernel of
    # previous observations. New coordinates use arbitrary linear forms.
    r = t*b
    coords = [tuple(int(i==j) for i in range(r)) for j in range(r)]
    test = [tuple(u) for u in product(range(p),repeat=r)]
    done = 0
    for prior in test:
        d = r-rank([prior],p)
        for lhs in product(test,repeat=t):
            for symbols in product(range(b+1),repeat=t):
                rem = 0
                together = [prior]
                for sh in range(b+1):
                    eq = [prior]
                    for i,bit in enumerate(symbols):
                        s = (bit+sh)%(b+1)
                        rhs = coords[i*b+s-1] if s else (0,)*r
                        eq.append(tuple(x-y for x,y in zip(lhs[i],rhs)))
                    rem += r-rank(eq,p)
                    together.extend(eq[1:])
                assert rem <= b*d
                assert rank(together,p)==r
                done += 1
    print("shift trials",t,b,p,done)


def plane():
    # Every rank-two presentation against one binary row with five copies.
    done = 0
    for a,b in combinations(range(1,64),2):
        span = {a,b,a^b}
        hit = sum(v in span for v in range(1,64,2))
        assert hit*2**(5-2) <= 2**5
        done += 1
    print("binary planes",done)


def ties():
    n = 0
    for b,m in [(1,5),(2,3),(3,3)]:
        for free in product(range(b+1),repeat=m):
            labels = tuple(range(1,b+1))+free
            c = [2*len(labels)+2]*len(labels)
            a = 0
            for p in range(1,b+1):
                d = a+labels.count(p)
                for j,l in enumerate(labels):
                    if l == p:
                        c[j] = F(a+d)-(F(1,d) if p==1 else 0)
                a = d
            allowed = {tuple(int(0<l<=p) for l in labels) for p in range(1,b+1)}
            for x in product(range(2),repeat=m+b):
                val = sum(x)**2-1-sum(cost*bit for cost,bit in zip(c,x))
                assert val <= 0 and (val==0)==(x in allowed)
                n += 1
    print("word tests",n)


if __name__ == "__main__":
    shifts(1,3,3)
    shifts(2,2,2)
    plane()
    ties()
