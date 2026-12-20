"""Exact taper and cap checks, including plateau seams and floor corners."""
from fractions import Fraction as F
from itertools import product


def check_width(R):
    # Grid z=n/4 and raw score increments p/4,q/4 bounded by two.
    def taper(n):
        return max(1024*16*R, 16*R*R-max(abs(n)-4*R,0)**2)

    unit = 16*R*R
    n_seam, n_floor, n_flat, n_interior = 0,0,0,0
    anchors = set(range(4*R-32,4*R+33))
    anchors.update(range(0,8*R+100,103))
    anchors.update(range(8*R-2400,8*R+50,7))
    for z in sorted(anchors | {-x for x in anchors}):
        T = taper(z)
        if R*T <= 1032*unit:
            assert 4*(T*R)**2 <= 4*(1032*unit)**2
            n_floor += 1
            continue
        for p,q in product(range(-8,9),repeat=2):
            # A rectangle containing z as one of its corners.
            args = [z,z+p,z+q,z+p+q]
            a,b,c,d = map(taper,args)
            assert 2*min(a,b,c,d) >= T
            assert R*min(a,b,c,d)>1024*unit
            assert R**2*abs(d-b-c+a) <= 8*unit
            assert R**2*abs(a*d-b*c) <= 24*unit**2
            if abs(z)<=4*R-16:
                assert a==b==c==d==unit
                n_flat += 1
            elif min(map(abs,args))<=4*R<max(map(abs,args)):
                n_seam += 1
            else:
                n_interior += 1
    assert min(n_floor,n_flat,n_seam,n_interior)>0
    return n_seam,n_floor,n_flat,n_interior


def multiplier():
    cases = 0
    for h in (0,4,64,1024,8192):
        A = 2**h
        for k in (-8192,-64,-1,0,1,64,8192):
            U = F(2)**k
            for s in (F(-1,2),F(-1,8),F(0),F(1,8),F(1,2)):
                T = U*(1+s)
                assert A*A*T/(A+T)**2 <= 2*A*A*U/(A+U)**2
                cases += 1
    return cases


if __name__=='__main__':
    tests = [check_width(R) for R in (2048,4096,8192)]
    print("seam, floor anchors, flat, other",tuple(map(sum,zip(*tests))))
    print(multiplier(),"multiplier checks")
