"""Exact sign updates, replacement, and mixture checks, plus a phase stress test."""
from fractions import Fraction as F
from math import comb, prod
from itertools import product

keep = F(99, 100)
q = (1-keep)/2


def replace(prob, n):
    out = prob.copy()
    for i in range(n):
        for w in list(out):
            if w[i] < 0:
                continue
            v = w[:i]+(-1,)+w[i+1:]
            out[w], out[v] = ((1-q)*out[w]+q*out[v],
                              q*out[w]+(1-q)*out[v])
    return out


def stopping(k, n):
    p = F(1, n)
    a = 1-p
    records = list(product((-1, 1), repeat=n))
    clean = []
    noisy = []
    for b in (0, 1):
        nodes = {j: F(comb(k,j), 2**k) for j in range(b, k+1, 2)}
        def evaluate(w):
            u, v = F(1), F(0)
            z = nodes
            for s in w:
                v = int(s == 1)*v + p/2*(u+s*sum(z.values()))
                u *= a/2
                z = {j: e*a**(j+1)*s/2 for j,e in z.items()}
            return u+v
        fin = {w: evaluate(w) for w in records}
        assert sum(fin.values()) == 1 and min(fin.values()) > 0
        obs = replace(fin, n)
        for w in records:
            val = (a/2)**n
            for t in range(n):
                tilt = sum(c*a**(j*t) for j,c in nodes.items())
                prefix = prod(w[:t+1])
                tail = prod(1-q if s==1 else q for s in w[t+1:])
                val += p*a**t*(1+keep**(t+1)*tilt*prefix)*tail/2**(t+1)
            assert val == obs[w]
        clean.append(fin)
        noisy.append(obs)
    diff = sum(prod(w)*(clean[0][w]-clean[1][w]) for w in records)
    assert diff == sum(p*a**t*(1-a**t)**k/2**k for t in range(n))
    chi = sum((noisy[0][w]-noisy[1][w])**2/noisy[1][w] for w in records)
    assert 0 < chi <= 2*sum(p*a**t*keep**(2*t+2)*(1-a**t)**(2*k)/4**k
                            for t in range(n))
    return 2*len(records)


def mixture(h, n):
    def delta(fun):
        return sum((-1)**j*comb(h,j)*fun(F(j, 2*h*n))
                   for j in range(h+1))/2**(h-1)
    A = keep**2/(q*(1-q))
    assert all(delta(lambda p:p**j) == 0 for j in range(h))
    direct = F(0)
    for k in range(n+1):
        d = delta(lambda p:(q+keep*p)**k*(1-q-keep*p)**(n-k))
        direct += comb(n,k)*d**2/(q**k*(1-q)**(n-k))
    assert direct == sum(comb(n,k)*A**k*delta(lambda p:p**k)**2
                         for k in range(h,n+1))
    return n+1


def frequencies(h, n):
    # Include arbitrarily small within-group spacing.
    ell = n//h
    xs = [0, 2.0**-55/n, 1/n, 0.33, 0.78, 1.0]
    good = 0
    for i in range(1,513):
        t = i/512
        zs = [(1+1j*t*x/n**0.5)**ell for x in xs]
        ratios = [abs(zs[j]-zs[k])/min(1,(xs[k]-xs[j])*n**0.5)
                  for j in range(len(xs)) for k in range(j+1,len(xs))]
        good += min(ratios) >= 1/(500*h)
    assert good > 384
    return good


if __name__ == "__main__":
    print("stopped cells",sum(stopping(k,n) for n in (6,7,8)
                              for k in (1,3,5)))
    print("count cells",sum(mixture(h,n) for n in (9,13,24)
                            for h in (1,3,5,7,9)))
    print("separating frequencies",sum(frequencies(h,n)
          for h in (5,7,9) for n in (72, 1000, 10000, 10**6)),
          "of", 512*12)
