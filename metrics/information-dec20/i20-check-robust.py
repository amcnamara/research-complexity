"""Independent exact checks for conditional sampling and priced compression."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def tv(x,y):
    return sum(abs(a-b) for a,b in zip(x,y,strict=True))/2


def pivots(L):
    # True continuations are ternary, pivots use fitted 2D coordinates.
    tau = F(1,L)
    for h in (F(1,4),tau):
        point = lambda u: (1-u,u,F(0))
        # Expensive R and cheap C are tied on the true conditional.
        # Row T alone changes between the fit and the source.
        fitted = [F(0),h,h,h/2,F(1)]
        true = list(map(point,fitted))
        true[-1] = (F(0),F(0),F(1))
        err = [tv(point(s),v) for s,v in zip(fitted,true)]
        prices = [F(0),F(1),F(0),F(0),F(0)]
        pairs = list(combinations(range(5),2))

        def maximize(weighted):
            def score(ab):
                i,j = ab
                d = abs(fitted[i]-fitted[j])
                return d/((tau+err[i])*(tau+err[j])) if weighted else d
            return [p for p in pairs if score(p)==max(map(score,pairs))]
        assert maximize(False) == [(0,4)]
        assert maximize(True) == [(0,1),(0,2)]
        for i,j in maximize(True):
            for k,x in enumerate(fitted):
                b = (x-fitted[i])/(fitted[j]-fitted[i])
                a = 1-b
                assert abs(a)*(err[i]+tau) <= err[k]+tau
                assert abs(b)*(err[j]+tau) <= err[k]+tau
                assert (a*2*L).denominator == 1
                assert tv(true[k],[a*r+b*s for r,s in zip(true[i],true[j])]) == err[k]
                if k==4:
                    assert b==1/h and a < 0
        # A pure mixture at R and at C tie for any target before pricing.
        # Assign R the wrong terminal symbol. The parent at C is common.
        generated = true.copy()
        generated[1] = true[-1]
        assert tv(true[1],generated[1]) == prices[1]
        assert true[1] == true[2]
        assert min((tv(true[2],true[j])+prices[j],j) for j in (1,2)) == (0,2)
        mass = F(1,2**40)
        prefix = [mass,mass,1-4*mass,mass,mass]
        assert sum(m*e for m,e in zip(prefix,err)) == mass
        wrong = sum(m*tv(true[j],generated[1] if j in (1,2) else generated[j])
                    for j,m in enumerate(prefix))
        repaired = sum(m*tv(true[j],generated[2] if j in (1,2) else generated[j])
                       for j,m in enumerate(prefix))
        assert wrong == 1-3*mass and repaired == 0
        # Raw determinant anchors force every mixture onto symbols 0,2.
        assert tv(true[2],(1-h,0,h)) == h
        print("pivot h, extrapolation, blind TV",h,1/h,wrong)


def path_counts(p,y):
    # Exact distribution of a two-letter path estimator with two queries per step.
    base = p[(y//2)*2]+p[(y//2)*2+1]
    if not base:
        return {F(0):F(1)}
    def bin2(r):
        return [(F(i,2),w) for i,w in enumerate(((1-r)**2,2*r*(1-r),r*r)) if w]
    result = defaultdict(F)
    for x,a in bin2(base):
        if x:
            for z,b in bin2(p[y]/base):
                result[x*z] += a*b
        else:
            result[F(0)] += a
    return result


def normalized():
    h = F(1,2**12)
    p = (1-h,0*h,h,0*h)
    rows = [p,(F(0),F(1,3),F(1,3),F(1,3)),p]
    c = [F(31),F(-32),F(1)]
    actual = estimated = lost = mass = deviations = F(0)
    for y in range(4):
        weights = [row[y] for row in rows]
        s = sum(weights)
        actual += abs(sum(x*a for x,a in zip(weights,c)))/2
        paths = [path_counts(row,y) for row in rows]
        for target,dist in zip(weights,paths):
            assert sum(dist.values()) == 1
            assert sum(x*w for x,w in dist.items()) == target
        for trial in product(*(row.items() for row in paths)):
            vals,probs = zip(*trial)
            w = prod(probs)
            norm = sum(vals)
            deviations += w*sum(abs(x-u) for x,u in zip(weights,vals))
            mass += w*s
            if not norm:
                lost += w*s
                continue
            estimated += w*s*abs(sum(x*a for x,a in zip(vals,c)))/(2*norm)
    assert mass == 3 and 0 < lost < mass
    assert abs(estimated-actual) <= max(map(abs,c))*deviations
    assert deviations**2 <= F(3**2*2**2,2)
    print("zero normalizer probability, signed bias",float(lost/mass),float(estimated-actual))


def withheld():
    # Uniform on three prefixes with three disjoint point-mass suffixes.
    # One label. Pick the most frequent prefix after seeing all six.
    counts = Counter()
    for batch in product(range(3),repeat=6):
        winning = max(range(6),key=lambda i:batch.count(batch[i]))
        for name,i in (("selected",winning),("fixed",0)):
            misses = 6-batch.count(batch[i])
            counts[name] += F(misses,5)
            if F(misses,5) <= F(1,3):
                counts[name+" bad"] += 1
    n = 3**6
    assert counts["fixed"]/n == F(2,3)
    assert counts["selected"] < counts["fixed"]
    assert counts["fixed bad"] < counts["selected bad"] <= 6*counts["fixed bad"]
    print("withheld means, selected/fixed tails",counts["selected"]/n,
          counts["fixed"]/n,counts["selected bad"],counts["fixed bad"],n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    pivots(128)
    normalized()
    withheld()
