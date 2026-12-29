"""Check every permitted padding on small masks and composed profiles."""
from itertools import product
from collections import Counter

tot = Counter()


def tails():
    # A monotone output at fixed raw word is a single cut in
    # the number of padding bits, even off the central band.
    for p in range(1,10):
        for g,n,c,pos in product(range(1,p+1),range(p+1),range(p+2),range(2)):
            if not all((j>=c)==pos for j in range(p+1) if p<=n+j<p+g):
                continue
            for q in range(p+1):
                if pos and p<=n+q:
                    assert q>=c
                if not pos and n+q<p+g:
                    assert q<c
                if not pos and n+q==p+g and q>=c:
                    tot['right endpoint'] += 1
                tot['tail checks'] += 1


def profiles():
    # Two calls can share the very same profiles and padding.
    p=5
    for g in range(1,5):
        for n,a,b in product(range(p+1),repeat=3):
            for t in range(0,2*p+1):
                alpha=[(t,2*p-t),(2*p-t,t)]
                for enabled in product(range(2),repeat=2):
                    def score(shift):
                        return any(e and n+a>=x+shift and n+b>=y+shift
                                   for e,(x,y) in zip(enabled,alpha))
                    def gate(q):
                        return any(e and p+a>=x+q and p+b>=y+q
                                   for e,(x,y) in zip(enabled,alpha))
                    pad=sum(gate(q) for q in range(1,p+1))
                    if score(0):
                        assert n+pad>=p
                    if not score(g):
                        assert n+pad<p+g
                    # The same proof works if a preceding gate
                    # picks a different winning profile at each q.
                    assert all(gate(q)==(q<=pad) for q in range(1,p+1))
                    tot['profiles'] += 1
                    if n+pad==p+g and score(g) and not score(g+1):
                        tot['gap lost at next threshold'] += 1


if __name__=='__main__':
    tails()
    profiles()
    print(dict(tot))
