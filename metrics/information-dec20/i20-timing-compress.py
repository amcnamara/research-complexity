"""Two-word compression controls, Python 3.13 stdlib."""
from fractions import Fraction as Q
from itertools import product
from math import comb, log2, prod


def agreements(p, q, labels):
    # Integrate the exponential residual tail at each winning word.
    assert sum(p) == sum(q) == 1
    for px, qx in zip(p, q):
        if px == 0:
            continue
        assert qx > 0
        penalty = sum(max(0, px*y/qx-x) for x,y in zip(p,q))
        err = penalty/(labels+penalty)
        assert err <= min(1, px/(labels*qx))
    return 1


def roles():
    # J=0 is used under both requests. Its best proposal depends on s.
    tests = [{0,1}, {2}, {3}, {0}, {1}]
    contexts = [(0,1,2), (0,3,4)]
    cap = log2(3)-2/3
    count = 0
    for s, js in enumerate(contexts):
        p = [Q(int(j in js),3) for j in range(5)]
        q = [Q(1,3)]+[Q(1,6)]*4
        assert abs(sum(x*log2(x/y) for x,y in zip(p,q) if x)-2/3) < 1e-12
        count += agreements(p,q,3)
        for x in range(4):
            total = 0
            for j in js:
                v = Q(2 if j == 0 and s else 1, 3)
                hit = int(x in tests[j])
                total -= log2(v if hit else 1-v)/3
                smooth = (v+Q(len(tests[j]),4))/2
                count += agreements([1-hit,hit], [1-smooth,smooth], 2)
            assert abs(total-cap) < 1e-12
    assert cap < 1
    return count


def products():
    # Sender support may be a strict subset of proposal support.
    rows = [[Q(1,2),Q(1,2),Q(0)], [Q(0),Q(1,7),Q(6,7)], [Q(1),Q(0),Q(0)]]
    proposal = [sum(r[i] for r in rows)/len(rows) for i in range(3)]
    count = 0
    for k in (1,2,3):
        words = list(product(range(3),repeat=k))
        for x in words:
            p = [prod(rows[i][a] for i,a in zip(x,w)) for w in words]
            q = [prod(proposal[a] for a in w) for w in words]
            for labels in (1,2,11):
                count += agreements(p,q,labels)
    return count


def rare():
    # Reveal a k-bit word with probability 1/7. Density variance is
    # quadratic in k. No fixed alphabet for transcript costs is assumed.
    for k in (4,32,512,2**18):
        variance = Q(6*k**2,49)
        assert variance > Q(k*k,10)
        for ell in (4,16,64,256):
            # Exact binomial tail at ell^(3/4) extra reveals.
            count = sum(comb(ell,i)*6**(ell-i) for i in range(ell+1)
                        if 7*i > ell and (7*i-ell)**4 >= 7**4*ell**3)
            assert Q(count,7**ell)**2 * ell <= Q(6,49)**2
    # Tiny output atom under the sender with much larger proposal mass.
    for d in (8,64,1024,4096):
        p = Q(1,2**d)
        assert p*(d-1)**2 < 1
        agreements([p,1-p], [Q(1,2),Q(1,2)], 2)


def repair():
    tests = 0
    for n in range(2,31):
        for w in range(n+1):
            for k in range(1,n+1):
                # Both a nearby and an unrelated design weight.
                for z in {k*w//n, k//3}:
                    pmf = {j:Q(comb(w,j)*comb(n-w,k-j),comb(n,k)) for j in range(k+1)}
                    assert sum(pmf.values()) == 1
                    mean = Q(w*k,n)
                    var = sum(p*(j-mean)**2 for j,p in pmf.items())
                    assert var <= k
                    drops = sum(p*max(0,j-z) for j,p in pmf.items())
                    assert max(0,drops-abs(mean-z))**2 <= k
                    tests += 1
    return tests


if __name__ == '__main__':
    print(roles(), "conditional proposal checks,", products(), "product races")
    rare()
    print(repair(), "hypergeometric repair bounds")
