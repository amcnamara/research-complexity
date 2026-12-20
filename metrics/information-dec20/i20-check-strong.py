"""Three-site reverse-order mask transport and exact integrated collision controls."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, log2

n = 3
r, q = F(1,3), F(2,3)
masks = range(8)
order = (2,0,1)


def mass(a):
    return r**a.bit_count()*q**(n-a.bit_count())


def restrict(x,a):
    return tuple(x[i] for i in range(n) if (a >> i) & 1)


def marginal(law,key):
    out = Counter()
    for state,w in law.items():
        out[key(*state)] += w
    return out


def tilt():
    raw = Counter()
    for x in product(range(4), repeat=n):
        for noise,coin,a in product((0,0,1),range(2),masks):
            j = (sum(x)+noise)%3
            z = tuple((x[i]+1+coin if a & (1<<i) else j+i+coin)%4 for i in range(n))
            raw[x,j,a,z,coin] += mass(a)/(4**n*6)
    assert sum(raw.values()) == 1
    pair = marginal(raw,lambda x,j,a,z,c:(x,z))
    common = {}
    cap = F(1,12**n)
    for (x,j,a,z,c),w in raw.items():
        if all(i != k for i,k in zip(x,z)):
            common[x,j,a,z,c] = w*min(F(1),cap/pair[x,z])
    delta = sum(common.values())
    Q = {k:w/delta for k,w in common.items()}
    assert all(w*delta <= raw[k] for k,w in Q.items())
    xz = marginal(Q,lambda x,j,a,z,c:(x,z))
    X = marginal(Q,lambda x,j,a,z,c:x)
    assert max(xz.values()) <= cap/delta
    # Counterexample to retaining the same domination constant on each input.
    bad = [(x,z) for (x,z),w in xz.items() if w*delta*3**n > X[x]]
    assert bad
    print("overlap", delta, "pairs exceeding naive conditional cap", len(bad))
    return Q,delta


def transport(Q):
    # Recursively couple the two binary prefixes, then recover Z and the private coin.
    xjb = marginal(Q,lambda x,j,b,z,c:(x,j,b))
    xj = marginal(Q,lambda x,j,b,z,c:(x,j))
    assert any(v != xj[x,j]*mass(b) for (x,j,b),v in xjb.items())
    links = defaultdict(dict)
    for (x,j),w in xj.items():
        active = 0
        front = {(0,0): w}
        for i in order:
            rows = Counter()
            update = active | (1<<i)
            for b in masks:
                rows[b & update] += xjb[x,j,b]
            nxt = Counter()
            for (b,a),v in front.items():
                b1 = b | (1<<i)
                p = rows[b1]/(rows[b1]+rows[b])
                common = min(p,r)
                for old,new,amt in [(1,1,common),(1,0,p-common),
                                    (0,1,r-common),(0,0,1-p-r+common)]:
                    if amt:
                        nxt[b | (old<<i), a | (new<<i)] += v*amt
            active, front = update, nxt
        for (b,a),v in front.items():
            links[x,j,b][a] = v/xjb[x,j,b]
    restored = Counter()
    for (x,j,b,z,c),v in Q.items():
        row = links[x,j,b]
        assert sum(row.values()) == 1
        for a,t in row.items():
            restored[x,j,b,z,c,a] += v*t
    assert marginal(restored,lambda x,j,b,z,c,a:(x,j,b,z,c)) == Q
    fresh = marginal(restored,lambda x,j,b,z,c,a:(x,j,a,z))
    joint = marginal(fresh,lambda x,j,a,z:(x,j,a))
    assert all(joint[x,j,a] == v*mass(a) for (x,j),v in xj.items() for a in masks)
    assert len(xjb) < len(xj)*8 and len(xj) < 64*3
    mismatch = sum(v*(a^b).bit_count() for (x,j,b,z,c,a),v in restored.items())/n
    print("null tilted masks", len(xj)*8-len(xjb), "mean mismatch", mismatch)
    return fresh, mismatch


def conditional_information(law):
    # Entropy diagnostics only. Transport, domination and collision are rational.
    def H(key):
        return -sum(float(v)*log2(v) for v in marginal(law,key).values())
    return (H(lambda x,j,a,z:(x,j,a)) + H(lambda x,j,a,z:(j,a,restrict(x,a),z))
            -H(lambda x,j,a,z:(x,j,a,z))-H(lambda x,j,a,z:(j,a,restrict(x,a))))


def collisions(law):
    cond, base = Counter(), Counter()
    for (x,j),w in marginal(law,lambda x,j,a,z:(x,j)).items():
        for T in masks:
            u = j,T,restrict(x,T)
            base[u] += w
            for i in range(n):
                cond[u,i,x[i]] += w
    chain = F(0)
    curve = [F(0)]*3
    for (x,j,a,z),w in law.items():
        m = n-a.bit_count()
        for i in range(n):
            if a & (1<<i):
                continue
            for B in masks:
                if B & (a | (1<<i)):
                    continue
                b = B.bit_count()
                T = a | B
                u = j,T,restrict(x,T)
                hit = w*cond[u,i,z[i]]/base[u]
                chain += hit/(m*comb(m-1,b))
                for k in range(3):
                    v = F(k,2)
                    curve[k] += hit*v**b*(1-v)**(m-1-b)/q
    assert chain > 0 and chain == q*(curve[0]+4*curve[1]+curve[2])/6
    return chain


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    Q,delta = tilt()
    fresh,p = transport(Q)
    cost = -log2(delta)/n
    info = conditional_information(fresh)
    old = conditional_information(marginal(Q,lambda x,j,b,z,c:(x,j,b,z)))
    binary = -p*log2(p)-(1-p)*log2(1-p)
    assert old <= n*cost and info <= old+n*(binary+2*p)
    print("tilted hidden information", round(old,8))
    integral = collisions(fresh)
    assert float(p)**2 <= cost and float(integral) <= info + 1e-10
    assert 66**4*24 <= 158**4
    print("collision integral", round(float(integral),8), "conditional information", round(info, 8))
