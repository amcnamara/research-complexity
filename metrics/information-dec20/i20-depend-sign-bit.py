"""Rational checks for a designated bit, pins and local projections."""
from itertools import product
from fractions import Fraction as F


def bern(q, d):
    return (d*q)/(1-q+d*q)


def covariance():
    n = rev = 0
    levels = [F(i,8) for i in range(1,8)]
    for a,b,w in product(levels,repeat=3):
        u = w*a+(1-w)*b
        h = min(u,1-u)
        for d in (1,2,10,10**40):
            cov = var = err = revcov = 0
            for q,mass in ((a,w),(b,1-w)):
                left,right = bern(q,F(1,d)),bern(q,d)
                var += mass*(q-u)**2
                err += mass*((1-q)*(q-left)+q*(right-q))
                cov += mass*((1-q)*(-u)*left+q*(1-u)*right)
                revcov += mass*((1-q)*(-u)*right+q*(1-u)*left)
            assert cov >= var+h*err
            n += 1
            rev += revcov < var
    assert rev > 0
    return n,rev


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def projectors():
    # w is scaled by the common row normalizer.
    def vector(k):
        return [F((-1)**i.bit_count(),1+(i%4)+k*(i//4)) for i in range(8)]
    def apply(v,w,axis,proj):
        out = [0]*64
        for k in range(8):
            row = [8*k+i if axis else k+8*i for i in range(8)]
            u = [v[j] for j in row]
            z = dot(w,u)/dot(w,w) if proj else sum(u)/8
            for j,x in zip(row,w):
                out[j] = z*x
        return out
    trials = holes = 0
    for a,b,k in product(range(3),range(3),range(25)):
        v = [F((i*k+3*i*i+1)%17 if (i+k)%5 else 0) for i in range(64)]
        w,z = vector(a),vector(b)
        x,y = apply(v,w,0,False),apply(v,z,1,False)
        px,py = apply(v,w,0,True),apply(v,z,1,True)
        assert dot(x,y) == dot(apply(py,w,0,False),apply(px,z,1,False))
        c = max(dot(w,w),dot(z,z))/8
        assert 2*abs(dot(x,y)) <= c*(dot(px,px)+dot(py,py))
        # A word-dependent multiplier can vary with the partner bits.
        g = [F((i%4)*(1+i%4+a*(i//4))) for i in range(8)]
        assert dot(w,g) == 0
        trials += 1
        holes += v.count(0)
    return trials,holes


if __name__=='__main__':
    print("covariance cases and reversed failures",covariance())
    print("projection pairs and null entries",projectors())
