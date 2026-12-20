"""Exact controls for j20-rank-gap-realization. Python 3.13 standard library only."""
from fractions import Fraction as F
from math import cos, sin, tau

b, R, keep = F(1, 300), F(149, 300), F(99, 100)
zero, one = (F(0), F(0)), (F(1), F(0))


def prod(u, v):
    x, y = u
    a, c = v
    return (x*a-y*c, x*c+y*a)


def cross(u, v):
    return u[0]*v[1]-u[1]*v[0]


def squared(u):
    return sum(x*x for x in u)


def rounded(theta, h, radius):
    # Trigonometry only proposes rational coordinates. Test all identities exactly.
    return tuple(round(radius*f(theta)/h)*h for f in (cos, sin))


def mixture(polygon, y):
    for j, u in enumerate(polygon):
        k = (j+1) % len(polygon)
        v = polygon[k]
        a = cross(y, v)/cross(u, v)
        c = cross(u, y)/cross(u, v)
        if min(a, c, 1-a-c) >= 0:
            t = (1-a-c)/2
            return [(j, a), (k, c), (0, t), (len(polygon)//2, t)]
    raise AssertionError((polygon, y))


def test(m):
    d = F(1, 100*m**3)
    h = d/100
    z = rounded(tau/m, h/4, 1-h)
    polygon = [rounded(tau*j/m, h/128, 1-h/32) for j in range(m)]
    polygon[0], polygon[m//2] = one, (-one[0], one[1])
    assert z[1] > 0 and squared(z) < 1
    assert all(squared(v) <= 1 for v in polygon)
    # Check the rational upper process one pure hidden input at a time.
    # Outcomes are (label, probability, destination). Index m is inactive.
    rows = [[(0, p/2, j) for j, p in mixture(polygon, prod(z, v))] +
            [(s, (1+s*v[0])/4, m) for s in (-1, 1)] for v in polygon]
    rows.append([(s, (1-d)/2, m) for s in (-1, 1)] +
                [(1, d/2, 0), (-1, d/2, m//2)])
    assert all(sum(p for _, p, _ in row) == 1 and min(p for _, p, _ in row) >= 0
               for row in rows)
    states = [(0, 1, *v) for v in polygon]+[(1, 0, *zero)]

    def clean(u, s):
        i, a, x, y = u
        if s:
            return ((1-d)*i/2+(a+s*x)/4, d*i/2, s*d*i/2, F(0))
        return (F(0), F(a)/2, *(v/2 for v in prod(z, (x, y))))

    def update(u, s):
        return tuple(keep*w+b*(x+y+t) for w, x, y, t in
                     zip(clean(u, s), *(clean(u, j) for j in (-1, 0, 1))))

    for u, row in zip(states, rows):
        for s in (-1, 0, 1):
            got = tuple(sum((b+keep*(r == s))*p*states[j][k] for r, p, j in row)
                        for k in range(4))
            assert got == update(u, s)

    I = 1/(1+2*d)
    pi = (I, 1-I, *zero)
    assert tuple(map(sum, zip(*(update(pi, s) for s in (-1, 0, 1))))) == pi

    def signed(u):
        return tuple(a-c for a, c in zip(update(u, 1), update(u, -1)))

    u, v, power = [], [], one
    t, g = pi, signed(pi)
    for j in range(17):
        u.append(sum(t[:2]))
        v.append(sum(signed(g)[:2]))
        assert v[j] == keep**2 * I*d/2 * R**j * power[0]
        power = prod(power, z)
        t, g = update(t, 0), update(g, 0)
    assert u[2]-u[1]**2 == keep**2 * (1-I)*I/4 > 0
    assert v[1]**2 > v[2]*v[0]
    trace = R+b*(1-d)
    det = b*((1-d)*R-d*b/2)
    for x, y, t in zip(u, u[1:], u[2:]):
        assert t == trace*y-det*x
    assert R**2-trace*R+det < 0 < (R+d*b)**2-trace*(R+d*b)+det
    e = F(1, 1000*m**3)
    assert d/149+2*F(5, 4)*h <= e
    assert 2*m*e < F(1, m**2)
    assert (m+1)*e*2*m**2/9 < F(1, 100)
    return 3*len(states), len(u)


if __name__ == "__main__":
    tests = [test(m) for m in list(range(4, 42, 2))+[64, 100]]
    print("polygons", len(tests))
    print("state-letter updates", sum(t[0] for t in tests))
    print("pairs of run statistics", sum(t[1] for t in tests))
