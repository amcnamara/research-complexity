"""Finite controls for the restricted price with few rare labels. Python 3."""
from fractions import Fraction as F
from itertools import combinations, product

def loss(j):
    return (j - 1) * (j - 2) // 2

def center():
    count = 0
    for r in range(6, 19):
        for m in range(r-5):
            f = 3*r - m - 6
            assert F(19, 60) > F(3, 10) and (r-F(19,10))/f > F(3,10)
            for h, b in product(range(7), range(f+1)):
                hits = set()
                for j in (1, 2):
                    for a in range(max(0,j+h-6), min(j,h)+1):
                        for c in range(max(0,r-j+b-f), min(r-j,b)+1):
                            hits.add(a+c)
                assert all(loss(x)==0 for x in hits) == (h==6 and b==0)
                count += 1
    return count

def law(p):
    # Unit-spaced points in the cumulative intervals give distinct labels.
    cumulative = [F(0)]
    for x in p:
        cumulative.append(cumulative[-1]+x)
    r = int(cumulative[-1])
    cuts = sorted({x % 1 for x in cumulative}|{F(1)})
    out = []
    for a, b in zip(cuts, cuts[1:]):
        s = tuple(int(any(u<=i+a<v for i in range(r)))
                  for u,v in zip(cumulative,cumulative[1:]))
        assert sum(s)==r
        out.append((b-a,s))
    assert [sum(z*x[i] for z,x in out) for i in range(len(p))]==p
    return out

def slot(bits, mandatory, m):
    x = list(bits)+list(mandatory)
    x += [0]*(m+6-len(x))
    return x+[1-a for a in x]+[0]*(m+6)

def word_tests():
    count = 0
    for m in range(7):
        for x in product((0,1),repeat=m+6):
            j = sum(x[m:])
            for v in range(1<<m):
                g = loss(j+sum(x[i] for i in range(m) if v>>i&1))
                # Two arbitrary test readings on the embedded label pairs.
                vals = (x[0]*x[-1]-2*x[1], x[0]+x[-1]-3*x[2])
                for z in vals:
                    # Blend in the case of a common center reading, scale 1/40.
                    shifted = [39*7+y for y in vals]
                    assert g+max(shifted)-(39*7+z) == g+max(vals)-z
                    count += 1
    return count

def transitions():
    lo, hi = F(7,24), F(3,10)
    trials = 0
    for m in range(1,6):
        r, k = 6+m, 3*(6+m)
        t = [lo+(hi-lo)*i/(m+1) for i in range(m+2)]
        for good in range(m+1):
            rare = [(u+v)/2 for j,(u,v) in enumerate(zip(t,t[1:])) if j!=good]
            p = rare+[(r-sum(rare))/(k-m)]*(k-m)
            assert sum(x<hi for x in p)==m
            masks = law(p)
            usable = []
            for j,(u,v) in enumerate(zip(t,t[1:])):
                beta = [min(F(1),max(F(0),(v-x)/(v-u))) for x in p]
                err = sum(min(b,1-b) for b in beta)
                if err==0:
                    usable.append(j)
                    active = [i for i,b in enumerate(beta) if b]
                    assert len(active)<=m
                    # Include mandatory labels even when an input flag is one.
                    for tail in [[],list(range(6)),list(range(k-6,k))]:
                        for prob,x in masks:
                            xx = slot([x[i] for i in active]+[0]*(m-len(active)),
                                      [x[i] for i in tail],m)
                            assert len(xx)==3*(m+6) and sum(xx)==m+6
                            for a in range(m+6):
                                for b in range(a+1,m+6):
                                    assert xx[a]*(1-xx[b]) == xx[a]-xx[a]*xx[b]
                                    assert xx[a+m+6]*xx[b+m+6] == 1-xx[a]-xx[b]+xx[a]*xx[b]
                                    trials+=1
                else:
                    assert err==F(1,2)
            assert usable==[good]
    return trials

def deletion():
    count = 0
    for l in range(3,32):
        for j in range(l+1):
            assert j*loss(j-1)+(l-j)*loss(j) == (l-2)*loss(j)+2-j
            count += 1
    return count

if __name__=="__main__":
    print("center classes",center(), "word and deficit checks",word_tests())
    print("slot pairs",transitions(),"deletions",deletion())
