"""Exact selection on adaptive finite trees, then numerical entropy checks."""
from collections import defaultdict
from fractions import Fraction as Rat
from itertools import product
from math import fsum, log2, prod


def entropy(table):
    def h(cols):
        masses = defaultdict(float)
        for item, p in table:
            masses[tuple(item[j] for j in cols)] += p
        return -fsum(p*log2(p) for p in masses.values())

    def cond(a, b=""):
        return h(a+b)-h(b)

    def info(a, b, c=""):
        return cond(a,c)-cond(a,c+b)
    return cond, info


def alice(history):
    return (sum(history)+len(history))%2 == 0


def paths(x, s, depth, history):
    if len(history) > depth or history[-3:] == (1,1,1):
        yield history, Rat(1)
        return
    src = x if alice(history) else s
    bit = src[(len(history)+sum(history))%len(src)]
    for response in range(2):
        for path, p in paths(x,s,depth,history+(response,)):
            yield path, p*Rat(3 if bit == response else 1,4)


def test(depth, singular):
    n = 3
    rows, mass, ideal = [], defaultdict(Rat), {}
    words = list(product(range(2), repeat=n))
    for s in words:
        if sum(s) != 1:
            continue
        for x in ([s] if singular else words):
            p = Rat(1,n)
            if not singular:
                p *= prod(Rat(3 if i==j else 1,4) for i,j in zip(x,s))
            for j in range(2):
                for t,q in paths(x,s,depth,(j,)):
                    for z in range(2):
                        w = p*q*Rat(7 if z == (sum(t)+s[0])%2 else 1,16)
                        rows.append(((x,s,t,z), w))
                        mass[x,s,z] += w
                        ideal[x,s,z] = p*Rat(4 if z == x[s.index(1)] else 1,5)
    assert sum(mass.values()) == sum(ideal.values()) == 1
    keep = {k:min(1,ideal[k]/w) for k,w in mass.items()}
    tilted = [(a,w*keep[a[0],a[1],a[3]]) for a,w in rows]
    alpha = sum(w for _,w in tilted)
    d = log2((n+1)/alpha)
    block, local = [], []
    for (x,s,t,z), w in tilted:
        p = float(w/alpha)
        block.append((dict(x=x,s=s,t=t,z=z,j=t[0]),p))
        for i in range(n):
            local.append((dict(x=x[i],s=s[i],u=(i,x[:i],s[i+1:],t),
                               z=z if s[i] else 2),p/n))
    H,I = entropy(block)
    h,info = entropy(local)
    x = n*h("x","s")-H("x","s")
    y = n*h("s","x")-H("s","x")
    o = n*h("z","xs")-H("z","xs")
    j = I("x","j","s")
    wrong, holes = 0., I("x","j")
    for i in range(1,depth+1):
        step = []
        for item,p in block:
            t = item["t"]
            if len(t) <= i:
                continue
            a,b = ("x","s") if alice(t[:i]) else ("s","x")
            step.append((dict(h=t[:i],a=item[a],b=item[b],m=t[i]),p))
        # Subnormalized information weights each history by its actual mass.
        _, mi = entropy(step)
        wrong += mi("b","m","ha")
        holes += mi("b","m","h")
    f,r,c = I("x","t","s"), I("s","t","x"), I("z","t","xs")
    F,R,C = [n*info(a,"u",b) for a,b in [("x","s"),("s","x"),("z","xs")]]
    ext = I("xs","t")
    tol = 2e-9
    assert abs(f+r-ext-j-wrong+holes) <= tol
    assert x+j+wrong+I("x","z","st") <= d+tol
    assert y+o <= d+tol
    assert max(F-f-x,R-r-y,C-c-o) <= tol
    assert F+R+C <= H("t")+2*d+tol
    rise = n*(h("z","su")-h("z","xsu"))
    assert -tol <= rise <= d+tol
    assert abs(n*h("z","xs")-C+rise-n*h("z","su")) <= tol
    return wrong, rise, F+R+C


if __name__ == "__main__":
    tests = [test(depth, singular) for depth in (0,1,2,3,5,7) for singular in (False,True)]
    assert max(t[0] for t in tests) > .001 and max(t[1] for t in tests) > .001
    print(len(tests), "adaptive tests. Max wrong leakage, entropy rise, summed charge")
    print([max(v) for v in zip(*tests)])
    # Opposite constant reports have no information, but a fair selector
    # selecting one publicly incurs one bit. Subtracting output entropy repairs it.
    for p in (.01, .13, .5, .91):
        law = [(dict(z=0,t=0),p),(dict(z=1,t=1),1-p)]
        H, I = entropy(law)
        assert I("z","t") > 0 and abs(I("z","t")-H("z")) < 1e-12
