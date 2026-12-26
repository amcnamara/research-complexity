"""Proof certificate for the dense entropy bound. Python 3.12+, no dependencies."""
from single import Box, S, dot, sign, target, sys
from math import prod


def balanced():
    def f(x):
        return [p+s*x for p, s in zip(target, sign)]

    def gap(x):
        r = f(Box(x, x))
        return prod(r[:4])-prod(r[4:])

    a, b = 0, S//100
    assert gap(a).b < 0 and gap(b).a > 0
    while b-a > 10**10:
        m = (a+b)//2
        x = gap(m)
        if x.a > 0:
            b = m
        else:
            assert x.b < 0
            a = m
    return f(Box(a, b))


def slope(t):
    z = 2*t-1
    if z.b < 0:
        z = -z
    return ((1+z)/(1-z)).ln()/z if z.a > 0 else Box(2)


MATCH = [[0, 1, 2, 3, 4, 5, 6, 7],
         [0, 2, 1, 3, 4, 6, 5, 7],
         [0, 3, 1, 2, 4, 7, 5, 6]]
PRICE = list(map(Box, [".01177", ".01075", ".01177"]))


def verify():
    a = balanced()
    assert all(x.a > 0 for x in a)
    n = range(8)
    M = [[Box(0)]*8 for _ in n]
    for k, perm in zip(PRICE, MATCH):
        pairs = list(zip(perm[::2], perm[1::2]))
        A, B, C, D = [a[i]*a[j] for i, j in pairs]
        R = A+B+C+D
        t, u = (A+C)/R, (A+D)/R
        # No square roots required.
        k2 = 4*slope(t)*slope(u)*(A*B/R)*(A*B/R)
        assert k2.a > (k*k).b
        for i, j in pairs:
            assert sign[i] == sign[j]
            M[i][j] = M[j][i] = -sign[i]*k
    beta = sum(PRICE)
    w = [x.ln()-s*beta/x for x, s in zip(a, sign)]
    v = [y.exp() for y in w]
    E, O = sum(v[:4]), sum(v[4:])
    assert ((E/(E+O))-Box(".25")).a > 0
    assert ((E/(E+O))-Box(".60")).b < 0
    for t in [Box(".25"), Box(".60")]:
        assert (t*(E/t).ln()+(1-t)*(O/(1-t)).ln()).b < 0
    rate = sum(p*(v-p.ln()) for p, v in zip(target, w))/Box(2).ln()
    assert rate.a > Box(".01521").b
    for i in n:
        M[i][i] = a[i]*a[i]
    for i in n:
        idx = range(4) if i < 4 else range(4, 8)
        group = sum(a[j] for j in idx)
        h = [a[i]*(int(i == j)-a[j]/group) if j in idx else Box(0) for j in n]
        for j in n:
            for t in n:
                M[j][t] += 2*h[j]*h[t]/3
    # Columns e_j - (a_j/a_7)e_7 span the hyperplane of mean-zero errors.
    basis = [[Box(int(i == j)) for i in range(7)]+[-a[j]/a[7]] for j in range(7)]
    H = [[dot([dot(row, x) for row in M], y) for y in basis] for x in basis]
    pivots = []
    for i in range(7):
        step = H[i][i]
        assert step.a > 0
        pivots.append(step.a)
        for j in range(i+1, 7):
            for t in range(i+1, 7):
                H[j][t] -= H[j][i]*H[i][t]/step
    return rate, min(pivots)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions required")
    rate, pivot = verify()
    print("Lower-bound expression in bits:", rate)
    print("Minimum of seven certified lower pivot bounds, rounded down in 10^-6:",
          pivot//(S//10**6))
