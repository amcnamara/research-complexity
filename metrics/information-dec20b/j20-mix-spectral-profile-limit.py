"""Checks for the split spectral profile comparison, using only the standard library."""
from fractions import Fraction as F
from itertools import product
from math import comb, erf, exp, log, log1p, sqrt


def posteriors():
    # Two dense and overlapping frames on x,y in four dimensions.
    # The first singular vector in each register is (1,1,1,1)/2.
    # Score sums are twice-scaled integers. Likelihood uses a Gaussian
    # with 1/(2s)=log(2), so posterior ratios are rational at integral centers.
    U = list(product((-1, 1), repeat=8))
    total = 0
    for strength, u, v in product((1, 17, -5), range(-3, 4), range(-3, 4)):
        obsweights = []
        ys = []
        for w in U:
            x,y = w[:4],w[4:]
            h,j = sum(x)//2, sum(y)//2
            z = sum(t*r for t,r in zip(x,y))-h*j
            assert h*j+z == sum(t*r for t,r in zip(x,y))
            ys.append((h*h+j*j, h*j, z))
            prior = strength*(z + x[1]*x[3] + 2*y[1] - h*j)
            score = prior - (h-u)**2 - (j-v)**2
            obsweights.append(F(2)**score)
            score2 = (prior-u*u-v*v-h*h-j*j + 2*u*h+2*v*j)
            assert obsweights[-1] == F(2)**score2
            total += 1
        prob = [float(t/sumobs) for sumobs in [sum(obsweights)] for t in obsweights]
        kl = sum(t*log(256*t) for t in prob if t)
        energy = sum(t*p[0] for t,p in zip(prob,ys))
        assert energy <= 4*kl + 4*log(2)+1.e-12
    return total


def dyadic():
    # Test the rank charge over many slices, including closed endpoints
    # and arbitrary concentrations near the moving cutoff.
    count = 0
    for n in (2**10,2**19,2**50,2**100,2**600):
        for j in range(1,31):
            for bump in (-1,0,1):
                # Tuple = multiplicity, squared scaled singular value.
                x = 4**j
                y = (x+bump)*4**j
                p = n//(2*(x+bump))
                q = n//(2*y)
                spectrum = [(p,F(x+bump)),(q,F(y))]
                r = n-p-q
                spectrum += [(r,(n-sum(m*t for m,t in spectrum))/r)]
                assert sum(m*t for m,t in spectrum)==n
                assert all(t>=0 for _,t in spectrum)
                charges = [F(4**b*sum(m for m,t in spectrum if t>4**b),n)
                           for b in range(65)]
                assert sum(charges) <= F(4,3)
                assert j*min(charges[j:2*j]) <= F(4,3)
                count += 1
    return count


def gap(d):
    if d == 0:
        return 0
    x = sqrt(log1p(d)/(2*d))
    return erf(x*sqrt(1+d))-erf(x)


def splits():
    cases = 0
    for i in range(1,33):
        v = F(i,32)
        for j in range(i+1):
            u = F(j,32)
            assert (u/v)**2*v + u*(v-u)/v == u
            assert ((v-u)/v)**2*v + u*(v-u)/v == v-u
            assert u*(v-u)/v - u/v*(v-u) == 0
            for c in (F(1,3),F(3),F(40)):
                assert gap(c*u) <= gap(c*v)
                for h,z in product((-2,0,3),(-1,0,5)):
                    assert (z*z/v+c*(h+z)**2 ==
                            (1+c*v)/v*(z+c*v*h/(1+c*v))**2+c*h*h/(1+c*v))
                    cases += 1
    return cases


def sample(m):
    # m head terms and m^2 tail terms. The normalizer-free candidate
    # matches the exact limiting head marginal and conditional mean.
    # This computes the ideal word density before implementing the
    # noisy projection list, to test the limiting TV calculation.
    a,v,c = .75,.25,3.
    def fair(n, scale):
        return [(scale*(2*i-n)/sqrt(n), comb(n,i)/(1<<n)) for i in range(n+1)]
    hvals = fair(m,sqrt(a))
    zvals = fair(m*m,sqrt(v))
    def weights():
        for h,p in hvals:
            mean = -c*v*h/(1+c*v)
            for z,q in zvals:
                yield p*q, exp(-c*(h+z)**2/2), exp(-c*h*h/(2*(1+c*v))+mean*z/v-mean*mean/(2*v))
    z1 = sum(p*f for p,f,g in weights())
    z2 = sum(p*g for p,f,g in weights())
    return sum(p*abs(f/z1-g/z2) for p,f,g in weights())/2


if __name__ == "__main__":
    print("posteriors",posteriors(),"spectra",dyadic(),"splits",splits())
    print("limits",gap(.75),gap(3))
    for m in (5,10,20,40,80):
        val = sample(m)
        print("head",m,"tail",m*m,"TV",val)
    assert abs(val-gap(.75)) < .002
