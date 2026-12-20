"""Exact determinant selection and cut decoupling controls."""
from itertools import combinations, product
from fractions import Fraction as F


def det(a):
    if not a:
        return 1
    return sum((-1)**k*x*det([z[:k]+z[k+1:] for z in a[1:]])
               for k,x in enumerate(a[0]) if x)


def dot(u,v):
    return sum(x*y for x,y in zip(u,v))


def principal(a,I):
    return det([[a[i][j] for j in I] for i in I])


def test_rows(rows):
    n = len(rows)
    G = [[dot(x,y) for x in rows] for y in rows]
    singular = minor_count = choices = 0
    old = 1
    for b in range(1,n+1):
        current = total = nonsingular = 0
        values = []
        for I in combinations(range(n),b):
            d = principal(G,I)
            assert d>=0
            adj = sum(principal(G,U) for U in combinations(I,b-1))
            total += adj
            current += d
            minor_count += 1
            if d:
                nonsingular += adj
                values.append(F(adj,d))
            else:
                singular += 1
        assert total == (n-b+1)*old and nonsingular <= total
        if current:
            assert min(values) <= F((n-b+1)*old,current)
            choices += 1
        old = current
    return minor_count,singular,choices


def corners():
    stats = [0,0,0]
    for power in (1,7,10**40):
        for n in range(2,8):
            for j in range(4):
                rows = [[power*int((k+j)%n==i) + ((k*i+j)%5-2) for i in range(n)]
                        for k in range(n)]
                if j == 1:
                    rows[0] = rows[1][:]
                if j == 2:
                    rows[-1] = [0]*n
                if j == 3:
                    rows = [[power+(k%2)*i for i in range(n)] for k in range(n)]
                stats = [u+v for u,v in zip(stats,test_rows(rows))]
    return stats


def cuts():
    trials = 0
    for n in range(2,7):
        A = [[(i*k+1)%4-2 for k in range(n)] for i in range(n)]
        for r in product((-1,1),repeat=n):
            M = [[dot(x,y)*u*v for x,u in zip(A,r)] for y,v in zip(A,r)]
            q = sum(M[i][j] for i in range(n) for j in range(n) if i!=j)
            t = 0
            for mask in product((0,1),repeat=n):
                t += sum(M[i][j] for i in range(n) for j in range(n)
                         if mask[i] and not mask[j])
            assert 4*t == 2**n*q
            trials += 1
    return trials


def soft_slice():
    # Uniform support on two neighboring count levels. At other
    # exteriors the limit can have zero mass, so only check realized rows.
    out = []
    for n in (3,5,7,9):
        h = (n-1)//2
        good = total = 0
        for x in product((0,1),repeat=n):
            if sum(x) not in (h,h+1):
                continue
            total += 1
            good += sum(x[1:]) == h
        assert F(good,total)==F(h+1,n)
        out.append(str(F(good,total)**3))
    return out


if __name__=='__main__':
    print("minors, singular, selections",corners())
    print("averaged cuts",cuts())
    print("triple floor fractions",soft_slice())
