"""Author controls for the capacity endpoint. Python 3.13 standard library."""
from fractions import Fraction as F
from math import log2, log, isclose
from random import Random


def kl(row, ref):
    return sum(a * log2(a / b) for a, b in zip(row, ref) if a)


def output(p, channel):
    return tuple(sum(a * x for a, x in zip(p, col)) for col in zip(*channel))


def price(p, channel):
    q = output(p, channel)
    return sum(a * kl(row, q) for a, row in zip(p, channel) if a)


def linear(p, channel, d):
    q = output(p, channel)
    return sum(a * (w - k) * log2(k / t)
               for a, row, dr in zip(p, channel, d) if a
               for w, k, t in zip(dr, row, q) if k)


def remainder(p, channel, d):
    return (sum(a * kl(dr, row) for a, row, dr in zip(p, channel, d) if a)
            - kl(output(p, d), output(p, channel)))


def near(a, b):
    assert isclose(a, b, abs_tol=2e-12, rel_tol=2e-12), (a, b)


def modes(c):
    # Inputs are (group, bit). Mode 2 reveals both groups.
    out = []
    for g in (0, 1):
        for bit in (0, 1):
            out.append(tuple(w * (int(b == bit) if m in (g, 2) else F(1, 2))
                             for m, w in enumerate(((1-c)/2, (1-c)/2, c))
                             for b in (0, 1)))
    return out


def controls():
    rng = Random(8675309)
    count = 0
    for c in (F(0), F(1, 2)):
        k = modes(c)
        w = ((1-c)/2, (1-c)/2, c)
        cap = (1+c)/2
        ds = [tuple(tuple(v / prob if j//2 == m else 0
                          for j, v in enumerate(row)) for row in k)
              for m, prob in enumerate(w) if prob]
        assert all(sum(row) == 1 for d in ds for row in d)
        for row in range(4):
            assert output(w, [d[row] for d in ds]) == k[row]
        for i in range(65):
            alpha = F(i, 64)
            p = (alpha/2, alpha/2, (1-alpha)/2, (1-alpha)/2)
            near(price(p, k), cap)
            scores = [price(p, d) for d in ds]
            for x, y in zip(scores, [alpha, 1-alpha, 1]):
                near(x, y)
            var = sum(t*(x-cap)**2 for t, x in zip(w, scores))
            near(var, c*(1-c)/4+(1-c)*(alpha-F(1, 2))**2)
            for d in ds:
                near(remainder(p, k, d), 0)
            count += 1

    lo, hi = 0., 1.
    for _ in range(60):
        mid = (lo + hi)/2
        if mid * 2**mid < 1:
            lo = mid
        else:
            hi = mid
    t = (lo+hi)/2
    k = ((t, 0, 1-t), (0, t, 1-t), (.5, .5, 0))
    pi = (.5, .5, 0)
    q = output(pi, k)
    for row in k:
        near(kl(row, q), t)
    z = (1-t, 1-t, -t)
    for row in k[:2]:
        near(sum(x*y for x, y in zip(z, row)), 0)
    assert sum(x*y for x, y in zip(z, k[-1])) > .3
    assert t*(1-t) > .22

    def prior():
        ar = [rng.randrange(5) for _ in k]
        return [x/sum(ar) for x in ar] if sum(ar) else pi

    for _ in range(2048):
        p, v = prior(), prior()
        eps = rng.uniform(.001, .99)
        a = rng.uniform(.001, .5)
        u = rng.uniform(.001, .9)
        ds = [tuple(tuple(x*(1+sgn*a*y*(i<2)) for x, y in zip(row, z))
                    for i, row in enumerate(k)) for sgn in (1, -1)]
        avg = sum(price(v, d)/2 for d in ds)
        label = kl((.5, .5), ((1+a*z[0])/2, (1-a*z[0])/2))
        assert -1e-12 <= avg-price(v, k) <= v[2]*label + 1e-12
        lhs = rhs = 0
        for sgn, d in zip((1,-1), ds):
            rev, req = (1-eps)*(1-sgn*u)/2, eps/2
            mass = rev + req
            post = req / mass
            lhs += rev*(t-price(pi, d))+req*(price(p,k)-price(p,d))
            rhs += mass*((post/eps-1)*linear(pi,k,d)
                         -(1-post)*remainder(pi,k,d)-post*remainder(p,k,d))
        near(lhs, rhs)
        near(t-price(p,k), kl(output(p,k),q))

    # Uniform over all priors by symmetry and concavity for each sign channel.
    gains = []
    for j in (2, 3, 4, 5, 6):
        u = 2.**(-3*j)
        a = .2*2.**(-j)
        ds = [tuple(tuple(x*(1+sgn*a*y*(i<2)) for x,y in zip(row,z))
                    for i,row in enumerate(k)) for sgn in (1,-1)]
        def forward(r, requested):
            v = ((1-r)/2, (1-r)/2, r)
            return sum(price(v,d)*(.5 if requested else .5*(1-sgn*u))
                       for d, sgn in zip(ds, (1,-1)))
        def best(req):
            l, h = 0., 1.
            for _ in range(75):
                x, y = (2*l+h)/3, (l+2*h)/3
                if forward(x,req) < forward(y,req):
                    l = x
                else:
                    h = y
            return max(forward(0,req),forward((l+h)/2,req))
        gain = t - (best(True)+best(False))/2
        gains.append(gain * 2**(4*j))
        assert .02 < gains[-1] < .023
        raw = sum(kl((.5-s*u/2,.5+s*u/2),(.5-u/4,.5+u/4))/2 for s in (0,1))
        assert abs(raw/u**2 - 1/(8*log(2))) < .001
    print("Balanced priors", count, "tight reveal", t)
    print("2048 cancellation and penalty controls. Scaled gains", gains)


if __name__ == "__main__":
    controls()
