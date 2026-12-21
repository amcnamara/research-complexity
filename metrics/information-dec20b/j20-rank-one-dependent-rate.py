"""Exact short-window controls for the one-dependent recovery proof."""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path

compile_signed = run_path(str(Path(__file__).resolve().parents[1] /
    "information-dec20" / "i20-rank-repair.py"))["compile_signed"]
one = F(1)
zero = F(0)
signs = (1, -1)


def matrix(*rows):
    return tuple(tuple(map(F, row)) for row in rows)


def mv(A, x):
    return tuple(sum(a*b for a, b in zip(row, x)) for row in A)


def table(D, n):
    state = {(): (one, zero, zero)}
    for t in range(n):
        for w in product(signs, repeat=t):
            u, v, z = mv(D, state[w])
            for y in signs:
                state[w+(y,)] = (state[w][0]+y*u, y*v, y*z)
    Fw = {w:v[0] for w, v in state.items()}
    assert sum(Fw[w] for w in product(signs, repeat=n)) == 2**n
    assert all(Fw[w] == Fw[w[::-1]] for w in Fw)
    return Fw


def cumulants(D, n):
    x = (one, zero, zero)
    k = [zero]
    for _ in range(n):
        u, v, z = mv(D, x)
        k.append(u)
        x = (zero, v, z)
    return k


def parity_rows(Fw, w):
    return [prod(w[:i])*Fw[w[:i]] for i in range(len(w)+1)]


def endpoints(a, z):
    value = zero
    out = []
    for x in a:
        value = x+z*value
        out.append(value)
    return out


def compare(P, Q, n):
    p, q = table(P, n), table(Q, n)
    dk = [x-y for x, y in zip(cumulants(P,n), cumulants(Q,n))]
    assert not P[2][1] and not Q[2][1]
    lambdas = sorted([D[i][i] for D in (P,Q) for i in (1,2)], key=abs)
    u, v, w, z = lambdas
    d = dk[:]
    for lam in lambdas:
        d = [b-lam*a for b,a in zip(d,[zero]+d)]
    assert not any(d[6:])
    err = max(sum(abs(p[x]-q[x]) for x in product(signs, repeat=j))/2**j
              for j in range(6))
    assert max(map(abs,d)) <= 16*36*err
    weights = {}
    for a in range(1,6):
        for l in range(n-a+1):
            N = n-a-l
            for i in range(N+1):
                for j in range(i,N+1):
                    key = (i,N-j)
                    weights[key] = weights.get(key,zero)+d[a]*u**l*w**(j-i)
    for x in product(signs, repeat=n):
        left = parity_rows(p,x)
        right = parity_rows(q,x[::-1])
        direct = prod(x)*(p[x]-q[x])
        assert direct == sum(left[i]*right[j]*dk[n-i-j]
                             for i in range(n) for j in range(n-i))
        L = endpoints(left,v)
        R = endpoints(right,z)
        assert direct == sum(L[i]*R[j]*f for (i,j),f in weights.items())
    return 2**n


def endpoint_train(D, z, n):
    """Cellwise evaluation of the scaled complex endpoint accumulator
    and direct comparison to the absolute-sum screen with a dummy word.
    """
    p = table(D,n)
    u,v = z
    site = []
    x0 = (one,zero,zero,one,zero,one)
    for y in signs:
        rows = [tuple((a+(y if i==j==0 else 0))/2 for j,a in enumerate(row))
                for i,row in enumerate(D)]
        site.append(tuple(row+(zero,zero,zero) for row in rows) +
                    (rows[0]+(u/2,-v/2,zero),
                     (zero,zero,zero,v/2,u/2,zero), (zero,)*6))
    V = zero
    for word in product(signs,repeat=n):
        col = x0
        a,b = zero, zero
        for y in word:
            col = mv(site[signs.index(y)],col)
        for value in parity_rows(p,word):
            a,b = a*u-b*v+value,a*v+b*u
        assert col[3:5] == (a/2**n,b/2**n)
        V += (abs(a)+abs(b))/2**n
    e = [tuple(F(i==j) for i in range(6)) for j in range(6)]
    site.append(((zero,)*6,)*5+(e[5],))
    end = [(tuple(s*x for x in e[j]),) for j in (3,4) for s in signs]
    end.append((e[5],))
    _, _, G = compile_signed(x0,[site]*n+[end],(one,),one)
    assert 1+2*V <= G <= 2*(1+2*V)


def dual(D, n):
    p = table(D,n)
    assert min(p.values()) >= 0
    J = S = zero
    # Real sign maximizing the endpoint integral, with alternating weights.
    g = {w: F(1 if sum(a*(-1)**i for i,a in enumerate(parity_rows(p,w)))
              >= 0 else -1) for w in product(signs,repeat=n)}
    cost = sum(abs(sum(a*(-1)**i for i,a in enumerate(parity_rows(p,w))))
               for w in g)/2**n
    for t in reversed(range(n)):
        for w in product(signs,repeat=t):
            l,r = w+(1,), w+(-1,)
            g[w] = (g[l]+g[r])/2
            if p[w]:
                b = (p[l]-p[r])/(2*p[w])
                q = (g[l]-g[r])/2
                J += p[w]*b*b/2**t
                S += p[w]*q*q/2**t
    assert S <= 2+4*J
    assert cost**2 <= 3*(1+n*(J+S))


if __name__ == "__main__":
    a = one-F(1,2**80)
    v = F(1,2**90)
    det = matrix((1,0,0),(0,0,0),(0,0,0))
    # Signed matrices include negatives, repeated roots, zero and near-unit roots.
    swap = matrix((0,1,0),(1,0,0),(0,0,0))
    repeated = matrix((0,F(1,4),0),(0,F(1,2),F(1,4)),(F(1,4),0,F(1,2)))
    thin = matrix((0,v,0),(0,a,v),(v,0,-a))
    # Edge products of biased iid signs with mean 3/5.
    edge = matrix((F(9,25),F(12,25),0),(F(12,25),F(16,25),0),(0,0,0))
    assert min(table(swap,3).values()) < 0
    pairs = [(det,swap),(repeated,thin),(edge,thin),(swap,repeated)]
    print("exact marked-interval and split identities",sum(compare(p,q,8) for p,q in pairs))
    for D in (det,edge):
        for n in range(1,10):
            dual(D,n)
    print("dual energy controls",18)
    settings = [(zero,zero),(one,zero),(F(3,5),F(-4,5))]
    for D,z in product((edge,swap),settings):
        endpoint_train(D,z,2)
    print("signed absolute-sum screens",6)
