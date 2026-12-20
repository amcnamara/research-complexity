"""Test the maximizing likelihood ratios, admissible garblings and omitted intervals."""
from itertools import product
from math import fsum, log, log2, inf


def slope(rho, a, g, u):
    return (1-rho)*fsum(y*log2(1+rho*x/((1-rho)*u*y))
                        for x,y in ((a,g), (1-a,1-g)) if y > 0)


def best(rho, b, c, d, u=None):
    """Find the active test by its equal-tangent condition."""
    u = d if u is None else u
    if b == inf:
        return 0., c/d
    if d <= c:
        return 0., 1.
    if d >= b+c:
        return c/(d-b), c/(d-b)
    k = (1-rho)/rho
    def h(z):
        return log(k+z)+(d/(b*u)-z)/(k+z)
    if h(0) <= h(d/(u*(d-c))):
        return 0., c/d
    lo, hi = 0., (d-c)/b
    for _ in range(55):
        a = (lo+hi)/2
        g = (c+b*a)/d
        if g >= 1 or h(a/(u*g)) < h((1-a)/(u*(1-g))):
            hi = a
        else:
            lo = a
    return lo, (c+b*lo)/d


def check(rho, b, c):
    last = None
    count = 0
    for j in range(1, 61):
        d = c+(1-c)*j/60
        a, g = best(rho,b,c,d)
        assert abs(g*d-b*a-c) < 1e-10
        top = slope(rho,a,g,d)
        if g < 1-1e-6 and a > 1e-9 and a < g-1e-7:
            x, y = a/g, (1-a)/(1-g)
            k = (1-rho)/rho
            u = log((k+y/d)/(k+x/d))
            if u > 1e-3:
                from math import expm1
                ratio = (expm1(u)-u)/(expm1(-u)+u)
                assert abs(1+c/b*(1+ratio)-y) < 1e-8*y
        # Brute all points on the tight budget and several off it.
        for z in range(41):
            aa = min(1., (d-c)/b)*z/40
            for q in (0., .25, 1.):
                gg = min(1., (c+b*aa)/d)
                assert slope(rho,aa,gg+(1-gg)*q,d) <= top+1e-9
                count += 1
        if last:
            a0, g0 = last
            if g0-a0 < 1e-10:
                assert abs(g-a)<1e-9
            else:
                # Draw the weaker bit given the previous (more informative) bit.
                diff = (g-a)/(g0-a0)
                off = a-a0*diff
                assert -1.e-8 <= off <= off+diff+1.e-9 <= 1+1e-8
                assert abs(g-(off+g0*diff)) < 1e-9
        last = a, g
    return count


def interval(rho, b, c, k):
    width = (min(1.,b+c)-c)/(2*k+1)
    out = []
    for arm in range(k):
        p = c+(1+2*arm)*width
        delta = []
        for j in range(100):
            u = p+(j+.5)*width/100
            a,g = best(rho,b,c,u)
            aa,gg = best(rho,b,c,p,u)
            delta.append(slope(rho,a,g,u)-slope(rho,aa,gg,u))
        assert min(delta) > 0
        out.append(fsum(delta)*width/100)
    return min(out)


if __name__ == '__main__':
    checked = 0
    boxes = list(product((.15,.5,.89), (.03,.4,.95,2.,128.), (.02,.3,.7)))
    for args in boxes:
        checked += check(*args)
    print(len(boxes), "parameter triples,", checked, "alternative slope checks")
    for b in (.1, .6, 2, 100., inf):
        print("b =", b, "three-arm midpoint diagnostics", interval(.5,b,.4,3))
