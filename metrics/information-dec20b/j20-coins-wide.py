"""One-dimensional table marginals and a numerical inverse Fourier control."""
from math import comb, pi, cos, sin, sqrt
from fractions import Fraction as F


def mass(n,c):
    # Two equally populated rows, probability of the retained column
    # 3/4 on the first row, 1/4 on the second. Condition on c total.
    h = n//2
    a = {i:comb(h,i)*comb(h,c-i)*9**i
         for i in range(max(0,c-h),min(h,c)+1)}
    s = sum(a.values())
    return {i:x/s for i,x in a.items()}


def fourier(p,z):
    lo = min(p)
    v = 0
    for t in range(max(p),lo-1,-1):
        v = z*v+p[t]
    return v*z**lo


def test(b):
    core = b//2
    c0 = core//2
    c1 = b//2+int(sqrt(b)/2)
    a = mass(core,c0)
    w = mass(b,c1)
    l = 4*b
    valid = list(mass(core,c1-c0))
    coeff = {j:1/l for j in valid}
    low = 1
    for r in range(1,l//2):
        t = 2*pi*r/l
        if t >= 1.1:
            break
        cutoff = 1 if t <= .8 else (1+cos(pi*(t-.8)/.3))/2
        z = complex(cos(t),sin(t))
        denom = fourier(a,z)
        low = min(low,abs(denom))
        assert abs(denom)>1e-10
        v = fourier(w,z)/denom*cutoff*(2/l)
        v *= z**(-valid[0])
        for j in valid:
            coeff[j] += v.real
            v *= z.conjugate()
    neg = -sum(min(0,v) for v in coeff.values())
    norm = sum(max(0,v) for v in coeff.values())
    factor = {k:max(0,v)/norm for k,v in coeff.items()}
    def tv(f):
        out = {}
        for i,v in a.items():
            for j,u in f.items():
                out[i+j] = out.get(i+j,0.)+u*v
        return sum(abs(w.get(i,0)-out.get(i,0)) for i in out.keys()|w.keys())/2
    naive = tv(mass(core,c1-c0))
    err = tv(factor)
    print(b,"min denominator %.2g  negative %.2g  TV %.2g  naive %.2g"%(low,neg,err,naive))
    return err


def variance():
    # Scalar Schur complement at the two central margin pairs.
    cases = 0
    for a,b in [(F(1,2),F(1,2)),(F(3,4),F(1,4)),(F(1,20),F(1,7))]:
        for freq in [F(1,20),F(1,2),F(4,5)]:
            u,v = freq*a*(1-a),(1-freq)*b*(1-b)
            val = u-u*u/(u+v)
            assert val==u*v/(u+v)>0
            for d in [F(1,2),F(1,8),F(1,1000)]:
                U,V = (1-d)*u,(1-d)*v
                assert val - U*V/(U+V)==d*val>0
                cases += 1
    return cases


if __name__ == "__main__":
    print("exact central comparisons",variance())
    err = [test(n) for n in (128,256,512,1024)]
    assert err[-1] < 1e-4 and err[-1] < err[0]/100
