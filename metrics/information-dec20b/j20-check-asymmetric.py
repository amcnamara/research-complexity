"""Exact controls for the one-bit loss with known exchangeable shells."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb


def tv(x,y):
    return sum(abs(x.get(k,0)-y.get(k,0)) for k in x.keys() | y.keys())/2


def rec(n,N,w):
    # (regular ones, exceptional bit) and total on identical draws.
    tag = defaultdict(F)
    d = F(N-n,N)
    for k,t in w.items():
        if k < n:
            tag[k,0] += t*(n-k)/n
        if k:
            tag[k-1,0] += t*k*(1-d)/n
            tag[k-1,1] += t*k*d/n
    out = defaultdict(F)
    for (k,i),p in tag.items():
        out[k+i] += p
    back = defaultdict(F)
    for k in range(n):
        live = tag[k,1]/d
        back[k] += tag[k,0]-(1-d)*live
        back[k+1] += live
    assert tv(back,w) == 0
    return tag, out


def check(n,N):
    den = 2**N
    deleted = {k:F(comb(N-1,k),den//2) for k in range(N)}
    laws = []
    for parity in (None,0,1):
        raw = {k:comb(N,k) for k in range(n+1) if parity is None or k%2 == parity}
        z = sum(raw.values())
        w = {k:F(v,z) for k,v in raw.items()}
        tagged, total = rec(n,N,w)
        assert tv(total,deleted) <= 1-F(z, den if parity is None else den//2)
        if parity is None:
            p = F(N,2*n)
            g = {k:comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)}
            assert tv(w,g)<F(1,8)
        else:
            laws.append((tagged,total))
    tag, anonymous = [tv(a,b) for a,b in zip(*laws)]
    assert tag >= F(N-n,N)/2
    return float(tag),float(anonymous)


def enumerate_deleted(N):
    by_parity = [defaultdict(int),defaultdict(int)]
    for word in product((0,1),repeat=N):
        for i in range(N):
            by_parity[sum(word)%2][i,word[:i]+word[i+1:]] += 1
    assert by_parity[0] == by_parity[1]
    assert set(by_parity[0].values()) == {1}
    return len(by_parity[0])


if __name__ == "__main__":
    print("matched completions",sum(enumerate_deleted(N) for N in range(2,13)))
    for n in (10,19,20,31,51,100,200,500):
        print(n,check(n,n+n//10),check(n,n+1))
