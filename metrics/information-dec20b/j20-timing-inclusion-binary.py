"""Floating-point diagnostics for the two-contact binary example. No solver needed."""
from math import cosh, exp, expm1, log, log1p, tanh


def h(p):
    return -p * log(p) - (1 - p) * log1p(-p) if 0 < p < 1 else 0.


def ell(t):
    return log(t) - log1p(-t)


def info(p, rows):
    r, s = rows
    return h(r + p * (s - r)) - (1 - p) * h(r) - p * h(s)


def g(p, rows):
    r, s = rows
    return -ell(r + p * (s - r)) * (s - r) + h(r) - h(s)


def solve(fn, a, b):
    val = fn(a)
    assert val * fn(b) < 0, (a, b, val, fn(b))
    for _ in range(56):
        m = (a + b) / 2
        if fn(m) * val > 0:
            a = m
        else:
            b = m
    return (a + b) / 2


def crit(x):
    m = tanh(x)
    return x * (x-m) * (1-m*m) / (2*m*(m-x*(1-m*m)))


def slope(x):
    m = tanh(x)
    return 4 * (1-x*(1-m*m)/m)


def test(k, penalty, density):
    def curve(q):
        return q * (1-q) * (k/2/cosh(k*q/2))**2 - penalty

    def symmetric(q):
        return log(cosh(k*q/2)) + penalty*h(q)

    def derivative(q):
        return k/2 * tanh(k*q/2) - penalty*ell(q)

    a, b = solve(curve, 0., .25), solve(curve, .25, 1.)

    def roots(u):
        return (solve(lambda q: derivative(q)-u, 1.e-12, a),
                solve(lambda q: derivative(q)-u, b, 1.-1.e-12))

    def delta(u):
        l, r = roots(u)
        return symmetric(r)-symmetric(l)-u*(r-l)

    u0 = solve(delta, derivative(a)+1.e-10, derivative(b)-1.e-10)
    q0, q1 = roots(u0)
    x0, x1 = k*q0/2, k*q1/2
    c0, c1 = crit(x0), crit(x1)
    assert c0 > c1 and q0 < density < q1

    def point(q, u, eta, p):
        x, y = -k*q*(1+eta), k*q*(1-eta)
        t = min(1., max(0., -p/expm1(x)-(1-p)/expm1(y)))
        r = t * exp(x) / (1-t+t*exp(x))
        s = t * exp(y) / (1-t+t*exp(y))
        assert abs(t-((1-p)*r+p*s)) < 2.e-12
        score = k*(p*(1-eta)*s - (1-p)*(1+eta)*r)
        height = q*score - info(p, (r, s)) + penalty*h(q)-u*q
        return height, score-penalty*ell(q)-u, (r, s)

    def contacts(c, eta):
        p = .5-c*eta
        l, r, u = q0, q1, u0
        for _ in range(14):
            def at(q):
                return point(q, u, eta, p)

            def second(q):
                eps = 1.e-6
                return (at(q+eps)[1]-at(q-eps)[1])/(2*eps)

            v, vl, dl = at(l)
            w, wr, dr = at(r)
            if max(abs(v-w), abs(vl), abs(wr)) < 2.e-14:
                break
            du = (w-v)/(r-l)
            l += (du-vl)/second(l)
            r += (du-wr)/second(r)
            u += du
        else:
            raise AssertionError("stationarity or equal heights failed")
        assert second(l) < 0 and second(r) < 0
        weight = (density-l)/(r-l)
        assert 0 < weight < 1
        balance = (1-weight)*g(p, dl)+weight*g(p, dr)
        return balance, l, r, u, dl, dr, weight, v

    for c in (c0, c1, (c0+c1)/2):
        eps = 1.e-6
        plus, minus = [contacts(c, e) for e in (eps, -eps)]
        for i, x in enumerate((x0, x1), 4):
            diff = (g(.5-c*eps, plus[i])-g(.5+c*eps, minus[i]))/(2*eps)
            assert abs(diff - slope(x)*(c-crit(x))) < 1.e-8

    eta = .001
    c = solve(lambda t: contacts(t, eta)[0], c1-.01, c0+.01)
    p = .5-c*eta
    balance, l, r, u, dl, dr, weight, height = contacts(c, eta)
    assert abs(balance) < 1.e-13 and g(p, dl) < 0 < g(p, dr)
    for j in range(1, 10001):
        assert point(j/10001, u, eta, p)[0] < height+5.e-13
    assert max(0., max(k*(2*p-1-eta), 0.)-u) < height

    def forward(a, b):
        return ((1-weight)*((1-l)*info(a, dl)+l*info(b, dl))
                + weight*((1-r)*info(a, dr)+r*info(b, dr)))

    kernel = [((1-weight)*l*i+weight*r*j)/density for i, j in zip(dl, dr)]
    f = forward(p, p)
    rev = h(density)-(1-weight)*h(l)-weight*h(r)
    cap = info(solve(lambda t: g(t, kernel), .001, .999), kernel)
    assert density * cap < f < cap and rev > 0
    for j in range(1001):
        assert forward(j/1000, j/1000) <= f+1.e-13
    req = weight*(r-l)*g(p, dr)
    step = req/8
    assert forward(p, p+step) > f
    assert forward(p-step, p) > f
    print(f"k={k}, penalty={penalty}, density={density}, K={kernel}, "
          f"q=({l:.6g},{r:.6g}), f={f:.9g}, R={rev:.9g}, requested slope={req:.6g}")


if __name__ == "__main__":
    for params in ((4., .32), (4., .40), (5., .48)):
        for rho in (.25, .50, .60):
            test(*params, rho)
