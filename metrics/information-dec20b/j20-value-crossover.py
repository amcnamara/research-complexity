"""Finite exact controls for fair flags and the three-bias comparison."""
from fractions import Fraction as F
from itertools import product
from math import prod


def flag_checks():
    events = fibers = 0
    for vals, h in [((-1, 1), 3), ((-1, 0, 1), 2)]:
        X = list(product(map(F, vals), repeat=h))
        rows = list(product((0, 1), repeat=h))
        for s in (F(0), F(1, 11), F(1, 4)):
            table = []
            flags = {}
            for x in X:
                def rest(*skip):
                    return prod(1+s*t for j, t in enumerate(x) if j not in skip)
                Z = rest()
                A = sum(t*rest(j) for j, t in enumerate(x))
                B = sum(t*u*rest(j,k) for j,t in enumerate(x)
                        for k,u in enumerate(x) if k != j)
                z = w = k = v = F(0)
                for R in rows:
                    weight = prod(1+2*s*t for t,r in zip(x,R) if r)/F(2**h)
                    flags[x,R] = weight
                    W = sum(t for t,r in zip(x,R) if not r)
                    V = sum(t*t for t,r in zip(x,R) if not r)
                    z += weight
                    w += weight*W
                    k += weight*W*W
                    v += weight*V
                assert z == Z and 2*w == A and 4*(k-v) == B
                assert abs(2*w/z-sum(x)) <= h*s/(1-s)
                table.append((Z,A,B,w,k,v))
            for mask in range(1, 2**len(X)):
                I = [j for j in range(len(X)) if mask>>j&1]
                Z,A,B,w,k,v = map(sum,zip(*(table[j] for j in I)))
                # All masses here are in units of a single base atom.
                delta = F(1,3)
                G = Z+delta*len(I)
                assert G*B-A*A == 4*(G*(k-v)-w*w)
                residual_mass = F(0)
                for R in rows:
                    units = len(vals)**R.count(0)
                    groups = {}
                    for j in I:
                        a = tuple(t for t,r in zip(X[j],R) if r)
                        groups.setdefault(a,[]).append(flags[X[j],R])
                    for group in groups.values():
                        assert min(group) == max(group)
                        if F(len(group),units) < delta**2*len(I)/len(X):
                            residual_mass += sum(group)
                        fibers += 1
                assert residual_mass <= delta**2*len(I)
                assert residual_mass <= delta*G
                events += 1
    return events, fibers


def barrier():
    count = 0
    for z,L in product(range(1,5),repeat=2):
        for y,D in product(range(-120,121),range(26)):
            t = min(0,y)+3*L*z
            if 2*t <= y+D*z*z:
                continue
            for s in range(2*z+1):
                v = F(y,2*z)+D*(z-s)
                assert abs(v) <= 9*L
                count += 1
    return count


def revisits():
    # The first observer speaks on steps 1 and 3. The comparator is
    # normalized once per observer, even when later revisited.
    X = list(product((-1,1), repeat=2))
    count = 0
    for z,d in product((F(1,8),F(1,10)),(F(1,5), F(1,17))):
        def comp(x):
            return (prod(1+2*z*t for t in x)+d)/(4*(1+d))
        def good(x):
            return prod(1+z*t for t in x)/4 if sum(x) <= 0 else F(0)
        def path(x,y):
            return (x[0], y[(x[0]+1)//2], x[1]*y[(x[0]+1)//2])
        for depth in (1,2,3):
            total = F(0)
            for prefix in product((-1,1), repeat=depth):
                pairs = [(x,y) for x,y in product(X,repeat=2)
                         if path(x,y)[:depth] == prefix]
                X0,Y0 = map(set,zip(*pairs))
                assert len(X0)*len(Y0)==len(pairs)
                total += sum(map(comp,X0))*sum(map(comp,Y0))
                safe = sum(good(x)*(good(y) if depth>1 else F(1,4)) for x,y in pairs)
                assert safe == sum(map(good,X0))*(sum(map(good,Y0)) if depth>1 else 1)
                count += 1
            assert total == 1
    return count


if __name__ == "__main__":
    print("events and fibers", flag_checks())
    print("slope comparisons", barrier())
    print("prefixes", revisits())
