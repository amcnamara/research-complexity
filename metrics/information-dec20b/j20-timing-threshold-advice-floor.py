"""Exact checks of null padding, transform signs and pilot-selected channels."""
from fractions import Fraction as Q
from itertools import product


def total(xs):
    return sum(xs, Q(0))


def law(m, i, side, harmonic):
    a = [1/(abs(x-i)*harmonic) if (x-i)*side > 0 else Q(0) for x in range(1, m+1)]
    assert sum(a) <= 1
    return [1-sum(a)] + a


def reply(x, q):
    yes = total(t*r for t, r in zip(x, q))
    return 1-yes, yes


def chi(p, q):
    return total((x-y)**2/y for x, y in zip(p, q))


def channel(q, pairs, harmonic):
    m = len(pairs)
    out, costs = [], []
    for i, (u, v) in enumerate(pairs, 1):
        p, r = reply(u,q), reply(v,q)
        bound = Q(0)
        for bit in (0,1):
            probs = q if bit else [1-a for a in q]
            assert 2*max(probs) <= 3*min(probs)
            f = [a/probs[0]-1 for a in probs]
            assert max(map(abs,f)) <= 1
            a = total(f[x]/(i-x) for x in range(1,m+1) if x != i)
            assert probs[0]*a == harmonic*(p[bit]-r[bit])
            bound += probs[0]*a*a
        assert chi(p,r)*harmonic**2 <= 2*bound
        out.append((p,r))
        costs.append(bound)
    return out, costs


def run(m):
    harmonic = total(Q(1,j) for j in range(1,m+1))
    pairs = [(law(m,i,-1,harmonic), law(m,i,1,harmonic)) for i in range(1,m+1)]
    for i, (u,v) in enumerate(pairs,1):
        assert sum(v[1:i+1]) == 0
        if i > (m+1)//2:
            assert sum(u[1:i+1]) >= Q(1,2)
    # Distinct nonconstant mechanisms, plus both constant channels.
    def binary(j):
        return [Q(2+int(1 <= x <= j),5) for x in range(m+1)]
    table = []
    for q in ([Q(t,5) for t in row] for row in product((2,3),repeat=m+1)):
        out, costs = channel(q,pairs,harmonic)
        for s in range(1,5):
            assert sum(c**s for c in costs) <= m*(4*s)**(2*s)
        table.append((out,costs))
    for h in range(4):
        menu = table[::max(1,len(table)//(2**h))][:2**h]
        best = [max(w[1][i] for w in menu) for i in range(m)]
        s = h+1
        assert sum(c**s for c in best) <= sum(c**s for w in menu for c in w[1])
        assert sum(best) <= m*32*s**2
    # Actual binary pilot chooses which of two second channels is used.
    candidates = [channel(binary(j), pairs, harmonic)[0] for j in range(1,m+1)]
    gaps = paths = 0
    for pilot, a, b in product(candidates, repeat=3):
        chosen = left = right = Q(0)
        for ((p,r),(p0,r0),(p1,r1)) in zip(pilot,a,b):
            c0, c1 = chi(p0,r0), chi(p1,r1)
            step = p[0]*c0+p[1]*c1
            chosen += step
            left += c0
            right += c1
            pjoint = [p[z]*v for z,row in enumerate((p0,p1)) for v in row]
            qjoint = [r[z]*v for z,row in enumerate((r0,r1)) for v in row]
            tv = total(abs(x-y) for x,y in zip(pjoint,qjoint))/2
            assert 2*tv**2 <= chi(p,r)+step
            paths += 1
        gaps += int(chosen > max(left,right))
    return len(table)*m, paths, gaps


if __name__ == "__main__":
    tests = [run(m) for m in range(2,8)]
    counts = list(map(sum, zip(*tests)))
    assert counts[-1] > 0
    print("channel rows, adaptive row tests, strict selection effects", *counts)
