"""Exact checks of the fixed-order marginal test on the published relaxation."""
from itertools import combinations, product
from fractions import Fraction as F

splits = rows = ranks = sides = 0
for p in range(0, 6):
    d, m = p+4, p+2
    free = range(1, d)
    pairs = list(combinations(range(d), 2))
    for r in range(p+1):
        for fix in combinations(range(d), r):
            splits += 1
            units = [i for i in fix if i]
            left = m-len(units)
            assert left >= 2
            # Pieces of total mass m, including selector 0 at one throughout.
            pieces = [(1, [1]+[int(i==j) for i in free]) for j in units]
            pieces.append((left, [1]+[F(int(i not in fix),left) for i in free]))
            assert sum(w for w,x in pieces)==m
            for i in range(d):
                assert sum(w*x[i] for w,x in pieces)==(m if i==0 else 1)
            for w,x in pieces:
                assert all(x[i] in (0,1) for i in fix)
                for i,j in pairs:
                    y = x[j] if i==0 else 0
                    assert max(0,x[i]+x[j]-1)<=y<=min(x[i],x[j])
            # Multiply the fixed-pivot slot identity by residual mass.
            for bits in product(range(2), repeat=d):
                if not any(bits):
                    continue
                e = bits[0]
                t = sum(bits[i] for i in free if i not in fix)
                miss = left*sum(bits[1:])
                extra = left*sum(bits)*(1-e)
                slots = left*(1-e)+miss+e*t+extra-(1-e)*t+(d-sum(bits))*miss
                direct = left*(1-e)-t+2*e*t+extra+(d+1-sum(bits))*miss
                assert slots == direct and slots >= 0
                rows += 1
    for t in range(m+2):
        assert 1-t+t*(t-1)//2>=0
    assert len(free)-m==1

# Three possible regimes for two free variables after fixing other labels.
for den in range(1,9):
    for x,y in product(range(den+1), repeat=2):
        for z in range(max(0,x+y-den),min(x,y)+1):
            mass = (z,x-z,y-z,den-x-y+z)
            assert min(mass)>=0 and sum(mass)==den
            assert mass[0]+mass[1]==x and mass[0]+mass[2]==y
            sides += 1

def rank(vectors):
    basis = {}
    for v in vectors:
        v = list(map(F,v))
        for i,row in basis.items():
            if v[i]:
                v = [a-v[i]*b for a,b in zip(v,row)]
        if any(v):
            i = next(j for j,t in enumerate(v) if t)
            basis[i] = [t/v[i] for t in v]
    return len(basis)

for d in range(2,7):
    words = list(product(range(2),repeat=d))
    def image(x):
        return (1,)+x+tuple(i*j for i,j in combinations(x,2))
    for a in words[1:]:
        hits = [image(x) for x in words if sum(i*j for i,j in zip(a,x))==1]
        small = [v for v in hits if sum(v[1:d+1])<=3]
        r = d-sum(a)
        assert rank(hits)==rank(small)==sum(a)*(r+1)+r*(r-1)//2
        ranks += 1
print("disjunctions, slot checks, atoms, face ranks",splits,rows,sides,ranks)

# Slacks controlling membership in a winning face at a binary corner.
checks = 0
for d in range(2, 7):
    for x in product(range(2),repeat=d):
        for u in product(range(2),repeat=d):
            t = sum(i*j for i,j in zip(x,u))
            E = 1-t+2*sum(x[i]*x[j]*u[i]*u[j] for i,j in combinations(range(d),2))
            assert E == (1-t)**2 and abs(t-1)<=E
            for j in range(d):
                assert abs(sum(u[i]*x[i]*x[j] for i in range(d))-x[j])<=E
            checks += 1
print("binary corner checks",checks)
