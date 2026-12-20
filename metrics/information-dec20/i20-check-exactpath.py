"""Sparse posterior control in the true prefix inner product, with Decimal logs."""
from decimal import Decimal as D, getcontext, ROUND_CEILING

getcontext().prec = 510
one = D(1)
ids = range(3)
N = q = r = 3
theta = one / 8
R = (r + 1) / theta
L = 4 * R
lam = theta / (2*q)
d = theta**2 / (64*r*L**2)
A = (100*N*r/d).to_integral_value(rounding=ROUND_CEILING)
J = A**6+1
zeta = theta / (100*L*r*J)
B = 64*R*L/zeta
kappa = zeta / (16*B)


def run(k):
    rare = one / 2**k
    pi = [(1-rare)/2, (1-rare)/2, rare]

    def avg(fn):
        return sum(pi[i]*fn(i) for i in ids)

    def dot(x, y):
        return avg(lambda i: x[i]*y[i])

    # Original law on (i, i, i mod 2). Prediction 1 for the last bit.
    mu = [pi[0]+pi[2], pi[1]]
    nxt = -sum(a*a.ln() for a in mu)
    assert nxt <= 8*theta
    assert abs(avg(lambda i: pi[i]*(1/pi[i])**2)-r) < D("1e-480")
    # The rare letter was missed by the normalizer batch.
    estimate = [one/2, one/2, D(0)]
    assert max(abs(a-b) for a, b in zip(pi, estimate)) < lam
    q0 = [[min(R, max(1/R, D(i == j)/(estimate[j]+lam))) for j in ids]
          for i in ids]

    def loss(pred):
        return avg(lambda i: -(pi[i]*pred[i][i]).ln()-1
                   + avg(lambda j: pred[i][j]))

    base = loss(q0)
    assert base <= nxt+2*theta
    # Two identical probes, third different only on the rare address.
    probes = [[one]*3, [one]*3, [one, one, one/2]]
    h = [avg(lambda i: q0[i][j].ln()).exp() for j in ids]
    assert min(h) >= 1/R and max(h) <= 1
    H = [[(h[j]/q0[i][j]).ln() for j in ids] for i in ids]
    for j in ids:
        g = [avg(lambda i: f[i]*H[i][j]) for f in probes]
        g[0] += kappa*h[j]
        assert sum(x*x for x in g) <= (zeta/(10*B))**2
    joint = avg(lambda i: H[i][i])
    assert joint < -3*theta
    assert loss([h]*3)-base <= zeta/10-joint

    # Columns indexed by anchors, C updated as an operator on values.
    cols = [[H[a][i]/L for i in ids] for a in ids]
    C = [[D(i == j) for j in ids] for i in ids]

    def apply(f):
        return [sum(row[j]*f[j] for j in ids) for row in C]

    def add(f):
        y = apply(f)
        denominator = 1+dot(f, y)
        for i in ids:
            for j in ids:
                C[i][j] -= y[i]*pi[j]*y[j]/denominator
        return dot(y, y)/denominator

    for f in probes:
        add(f)
    residuals = [dot(apply(x), apply(x)) for x in cols]
    residual = avg(lambda i: residuals[i])
    assert residual >= 16*d
    a = residuals.index(max(residuals))
    f = [x+d*(-1)**i for i, x in enumerate(cols[a])]
    before = sum(C[i][i] for i in ids)
    gain = add(f)
    assert abs(before-sum(C[i][i] for i in ids)-gain) < D("1e-490")
    assert gain >= d/2
    print(k, "next/base/trace/residual/gain",
          [float(x) for x in (nxt, base, joint/L, residual, gain)])


if __name__ == "__main__":
    for exponent in (800, 1000, 1200):
        run(exponent)
