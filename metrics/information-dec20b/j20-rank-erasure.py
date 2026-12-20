"""Exact erased pair simulator and nonidentical exposure checks."""
from fractions import Fraction as F
from itertools import product
from math import prod, sqrt
from random import Random

rng = Random(23)


def test_pair(bits):
    # Nonuniform input, missing cells, three non-null labels.
    a = F(1, 2**bits)
    weights = (1-a, F(0), a)
    conditional = ((a, F(0), 1-a), (F(0), 1, F(0)), (a, 1-a, F(0)))
    d = F(1, 37)
    checked = 0
    for j in range(3):
        for w in product(range(3), repeat=j):
            mass = prod(weights[t] for t in w)
            def row(v, z):
                p = prod(weights[t] for t in v)
                c = conditional[sum(w+v) % 3]
                return p, p*int(z == 3), p*(c[z] if z != 3 else 0)
            cells = [row(v, z) for v in product(range(3), repeat=2-j)
                     for z in range(4)]
            total = envelope = remainder = F(0)
            for (p, u, x), (q, v, y) in product(cells, repeat=2):
                a1 = (1-d)*u+d*x
                a2 = (1-d)*v+d*y
                signed = -mass*d*d*(x-u)*(y-v)
                bound = mass*d*d*p*q
                assert abs(signed) <= bound
                sim = mass*((1-2*d)*u*v+d*x*v+d*u*y)
                assert sim == mass*a1*a2+signed >= 0
                total += sim
                envelope += 2*bound
                remainder += abs(signed)/2
                checked += 1
            assert total == mass
            assert remainder == 2*d*d*mass
            assert envelope == 32*d*d*mass
    return checked


def normalize(v):
    return [x/sum(v) for x in v]


def affin(p, q):
    return sum(sqrt(x*y) for x, y in zip(p, q))


def extraction():
    # Enumerate all histories of a correlated four-block candidate.
    r = [F(1, 11), F(2, 5), F(1, 7), F(1, 3)]
    label = [F(1, 4), F(3, 4)]
    # 0 erasure, 1 and 2 true labels
    rows = [[1-d, d*label[0], d*label[1]] for d in r]
    s = F(1, 4)
    pp = {(): F(1)}
    gg = {(): F(1)}
    weighted = bad = F(0)
    drop = 0.
    checks = 0
    for i, (d, p) in enumerate(zip(r, rows)):
        bef = affin(pp.values(), gg.values())
        prior_tv = sum(abs(pp[h]-gg[h]) for h in pp)/2
        bad_g, bad_w = F(0), 0.
        nextp, nextg = {}, {}
        local = 0.
        for h in pp:
            q = normalize([F(rng.randrange(1, 10)) for _ in p])
            if h in [(0,), (2, 1), (2, 2, 0)]:
                q = [F(1), F(0), F(0)]
            coef = sqrt(pp[h]*gg[h])
            loss = 1-affin(p, q)
            local += coef*loss
            if q[0] == 1 or abs(q[1]/(1-q[0])-label[0]) > s:
                assert loss + 1e-12 >= float(d*s*s/2)
                bad_g += gg[h]
                bad_w += coef
            for bit in range(3):
                nextp[h+(bit,)] = pp[h]*p[bit]
                nextg[h+(bit,)] = gg[h]*q[bit]
            checks += 1
        assert bad_g <= bad_w+float(prior_tv)+1e-12
        weighted += float(d)*bad_w
        bad += d*bad_g
        pp, gg = nextp, nextg
        after = affin(pp.values(), gg.values())
        assert abs(bef-after-local) < 1e-12
        drop += local
    tv = sum(abs(pp[h]-gg[h]) for h in pp)/2
    assert abs(1-drop-after) < 1e-12
    assert bad <= weighted+float(tv*sum(r))+1e-12
    assert weighted <= 2*drop/float(s*s)+1e-12
    return checks


def exposure():
    for k in range(3, 19):
        s = 2.**(-k)
        a = affin([.5-2*s, .5+2*s], [.5, .5])
        assert 1-a <= 8*s*s
        ds = [1/(j+2) for j in range(30)]
        whole = prod(1-d*(1-a) for d in ds)
        assert sqrt(1-whole*whole) <= 4*s*sqrt(sum(ds))+1e-11


def converse():
    count = 0
    for a in range(1, 9):
        for t in (2**8, 2**16, 2**64):
            p = t**a
            n = t
            L = t*p**4
            N = L*(n+p+1)
            d = F(1, p**4)
            rho = 64*4**2*(n+1)*d*d
            assert rho <= d/2
            assert N <= 3*p**6
            assert L*rho+L*d/t**2 <= 8*F(1, t)
            assert 2*p*rho/d <= F(4096, p*p)
            for exponent in range(1, 18):
                u = F(1, 2**(exponent*(6*a+2)))
                # Compare the interpolation inequality after squaring.
                assert min(F(1, t*t), p**6*u) <= F(1, 2**(2*exponent))
                count += 1
    return count


if __name__ == '__main__':
    print("paired cells", sum(test_pair(i) for i in (1, 4, 64, 1024)))
    print("tested histories", sum(extraction() for _ in range(50)))
    exposure()
    print("16 exposure scales")
    print("converse scales", converse())
