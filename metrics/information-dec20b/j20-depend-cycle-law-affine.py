"""Finite signed translation checks with holes and nonconstant site fields."""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction as F

S = tuple(range(6))


def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))


def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))


def inc(i,s):
    x = s//2
    y = (x+s%2)%3
    return ((2*i+1)*x+(i-3)*y, int(s == 0))


def field(i,s):
    return 1+(7*i+(i+1)*s)%4


def state(w, P):
    return tuple(map(sum, zip(*(inc(i,w[i]) for i in P)))) if P else (0,0)


def l1(x,y):
    return sum(abs(x[t]-y[t]) for t in x.keys() | y.keys())


def checks():
    n = 5
    I = set(range(n))
    fam = Counter({w: 1 for w in product(S, repeat=n)})
    for w in fam:
        for j in I:
            fam[w] *= field(j,w[j])
    center = Counter()
    for w,v in fam.items():
        center[state(w,I)[0]] += v
    Y = center.most_common(1)[0][0]
    law = [(w,v) for w,v in fam.items() if state(w,I)[0] == Y]
    moves = cycles = holes = 0
    for i in I:
        for k in range(n):
            for P in combinations(sorted(I-{i}), k):
                R = I-set(P)-{i}
                denom, num = Counter(), Counter()
                for u in product(S,repeat=len(R)):
                    v = 1
                    w = dict(zip(sorted(R),u))
                    for j in R:
                        v *= field(j,w[j])
                    a,b = state(w,R)
                    denom[Y-a] += v
                    num[Y-a] += (-1)**b*v

                def test(z):
                    a,b = z
                    return F((-1)**b*num[a],denom[a]) if denom[a] else F(0)

                pre, post, mu = Counter(), Counter(), Counter()
                for w,v in law:
                    z = state(w,P)
                    late = state(w,R)
                    g = (-1)**z[1]
                    mu[z] += v*g
                    pre[z,w[i]] += v
                    post[(late,state(w,I)[1]),w[i]] += v
                def per_key(counts):
                    total = Counter()
                    for (z,s), v in counts.items():
                        total[z] += v
                    return [sum(abs(6*counts[z,s]-total[z]) for z in total) for s in S]
                fwd, rev = per_key(pre), per_key(post)
                for s,t in permutations(S,2):
                    d = sub(inc(i,s),inc(i,t))
                    nxt = Counter({plus(z,d):v for z,v in mu.items()})
                    # The weight changes by at most two under insertion.
                    err = sum(v*abs((-1)**state(w,P)[1]-(-1)**state(w,set(P)|{i})[1])
                              *6 for w,v in law if w[i] in (s,t))
                    assert l1(nxt, mu) <= fwd[s]+fwd[t]+rev[s]+rev[t]+err
                    moves += 1
                for z in mu:
                    r = plus(z,inc(i,1))
                    h = r
                    lhs = F(0)
                    for s,t in [(0,1),(2,3),(4,5)]:
                        y = plus(h, sub(inc(i,s),inc(i,t)))
                        lhs += test(y)-test(h)
                        holes += int(not denom[h[0]])
                        h = y
                    assert h == plus(r,(0,1))
                    assert lhs == test(h)-test(r)
                    cycles += 1
    return len(law), moves, cycles, holes


if __name__ == "__main__":
    counts = checks()
    print("words, shift comparisons, cycles, holes",counts)
    assert counts[-1] > 0
