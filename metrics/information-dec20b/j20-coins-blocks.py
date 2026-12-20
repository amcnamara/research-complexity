"""Finite exact checks. Tiny instances test the identities, not limiting size."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2


def subspaces():
    # All subspaces of six bits via unique reduced bases.
    for piv in product((False,True),repeat=6):
        active = [i for i,yes in enumerate(piv) if yes]
        free = [(i,j) for i in active for j in range(i+1,6) if not piv[j]]
        for bits in range(1<<len(free)):
            basis = {i: 1<<i for i in active}
            for k,(i,j) in enumerate(free):
                basis[i] |= (bits>>k&1)<<j
            vectors = [0]
            for b in basis.values():
                vectors.extend([x^b for x in vectors])
            yield vectors


def shortened():
    masks = [sum(3<<(2*i) for i in range(3) if j>>i&1) for j in range(8)]
    cases = 0
    for V in subspaces():
        ranks = [sum(x&m==x for x in V).bit_length()-1 for m in masks]
        for e0 in range(8):
            e = max((j for j in range(8) if j&e0==e0),
                    key=lambda j:ranks[j]-j.bit_count())
            assert e.bit_count()-e0.bit_count() <= ranks[7]
            for s in range(8):
                if s&e:
                    continue
                words = [x for x in V if x&masks[e|s] == x]
                views = {x&masks[s] for x in words}
                assert len(views)*(1<<ranks[e])==len(words)
                assert len(views)<=1<<s.bit_count()
                cases += 1
    return cases


def character(d,v):
    return (d&v).bit_count()%2


def posterior():
    # Noisy W of X, a private randomizer and one correlated message.
    laws = defaultdict(lambda:[0]*16)
    for x,d,w,r in product(range(16),range(16),range(16),range(2)):
        m = (x+3*d+r+character(d,x))%5
        laws[w,m][d] += 7**(4-(x^w).bit_count())
    def H(p):
        return -sum(t*log2(t) for t in p if t)
    total = 0
    for weights in laws.values():
        p = [w/sum(weights) for w in weights]
        for threshold in (.01,.04,.1,.2):
            V = {0}
            for v in range(1,16):
                if abs(sum(t*character(d,v) for d,t in enumerate(p))-.5)>threshold:
                    V |= {x^v for x in V}
            assert (1-H([.5+threshold,.5-threshold]))*log2(len(V)) <= 4-H(p)+1e-10
            total += 1
    return total


def flip(i):
    # Intrinsic mismatch law q=1/8 for all fixed vectors of true mistakes.
    q = F(1,8)
    for x in range(1<<i):
        avg = F()
        for w in range(1<<i):
            t = (w^x).bit_count()
            avg += q**t*(1-q)**(i-t)*2**(x&~w).bit_count()*(1-2*q)**w.bit_count()
        assert avg <= 1
    return 1<<i


def rowcheck():
    # k=2, one trigger and one query. Conditional on every main mask,
    # labels have unchanged product distribution. Enumerate all tag cells.
    def v(a):
        return 0 if a&3 else a&12
    def swap(x,j):
        bits = (x>>j)&3
        return x^(3<<j) if bits in (1,2) else x
    count = 0
    for d,a in product(range(16),repeat=2):
        p = []
        for c in range(16):
            good = c.bit_count()%2 == character(d,v(a))
            p.append(F(3 if good else 1,32))
            for j in [0,2]:
                assert good == (swap(c,j).bit_count()%2 ==
                                character(swap(d,j),v(swap(a,j))))
        assert sum(p)==1 and sum(abs(t-F(1,16)) for t in p)==F(1,2)
        for j in range(4):
            for c in range(16):
                if c>>j&1 == 0:
                    assert p[c]+p[c^(1<<j)]==F(1,8)
                    count += 1
    return count


def constants():
    q,L = F(1,2**4096),2**4112
    # Exact binomial entropy bounds by clearing the logarithms.
    assert 16**16 < 2**8*15**15
    assert (4**4)**2 < 2**7*(3**3)**2
    assert 4096//128-1 == 31 and F(31,16)>F(5,4)
    assert q*L/128 == 512 and F(5,4) < L//64
    assert F(13,32)-F(4,16) >= F(1,8)


if __name__ == "__main__":
    constants()
    print("subspaces",sum(1 for _ in subspaces()),"shortenings",shortened())
    print("posterior checks",posterior())
    print("exponential moments",sum(flip(i) for i in range(1,7)))
    print("tag projection pairs",rowcheck())
