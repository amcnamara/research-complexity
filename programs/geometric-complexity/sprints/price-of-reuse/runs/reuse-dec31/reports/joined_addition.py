"""Exact finite controls for the startup report. No inference to arbitrary lifts."""
from fractions import Fraction as Q
from itertools import product

def energy(A):
    k = len(A)
    return sum(min(1, Q(A[i][j] * A[j][i], A[i][i] * A[j][j]))
               for i in range(k) for j in range(k)) / Q(k*k)

def check_controls():
    for k in range(1, 21):
        def table(off):
            return [[1 if i == j else off for i in range(k)] for j in range(k)]
        assert energy(table(1)) == 1
        assert energy(table(0)) == Q(1, k)
        assert energy(table(Q(1,k))) == Q(1,k) + Q(k-1,k**3) <= Q(2,k)
    eps = Q(1,5)
    cycle = [[(1,eps,1/eps)[(j-i)%3] for j in range(3)] for i in range(3)]
    assert energy(cycle) == 1
    assert cycle[0][1]*cycle[1][2]*cycle[2][0] == eps**3

def check_prices():
    # Evaluate the coefficient on E_k + E_ki by finite differences.
    # k is the bit of weight two, i is a data bit. h=0 means an earlier
    # stage using another register. b indicates membership of i in its mask.
    for h,b in product(range(2),repeat=2):
        for closing in (False,True):
            def value(k,i):
                s = 1 + b*i - 2*h*k
                return (s-1)**2 if closing else s*(s-1)//2
            single = value(1,0)-value(0,0)
            cross = value(1,1)-value(1,0)-value(0,1)+value(0,0)
            assert single + cross == h*((4-4*b) if closing else (1-2*b))

def check_join():
    # A segment in each of three directions. The old columns include
    # two negative points and their translates by two target points.
    def dot(w,v):
        return sum(a*b for a,b in zip(w,v))
    generators = ((1,1), (0,2), (2,-1))
    old = ((0,0),(1,-2))
    target = ((0,0),(-1,1))
    count = 0
    for w in product(range(-2,3), repeat=2):
        u = [dot(w,v) for v in generators]
        left = [v for a in u for v in (max(a,0),max(-a,0))]
        lo = min(dot(w,v) for v in old)
        h = min(dot(w,v) for v in target)
        for x in (None,*target):
            for q in old:
                gap = dot(w,q)-lo + (0 if x is None else dot(w,x)-h)
                for z in product((0,Q(1,3),1), repeat=len(u)):
                    right = [v for b in z for v in (b,1-b)]
                    direct = gap + dot(u,z)-sum(min(a,0) for a in u)
                    assert gap + dot(left,right) == direct
                    count += 1
    return count

if __name__ == "__main__":
    check_controls()
    check_prices()
    print("Controls exact. Joined entries checked:", check_join())
