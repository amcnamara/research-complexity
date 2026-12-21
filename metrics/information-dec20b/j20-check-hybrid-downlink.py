"""Exact hard-budget adaptive experiment and a reused-rounding failure."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

n = 4
Z = F(0)
def menu(t, w, j):
    # The channel sees only its user number, one public bit (except
    # before the first reply), and its own private instruction string.
    return tuple(F(((t+1)*(i+1)+2*w+len(j)+sum(j)*(i+2)) % 7-3, 24)
                 for i in range(2))


def record(y):
    # Public bit before user two. Use either all remaining bits at
    # user three, or defer one bit to user four.
    w = y[0]
    return ((0, ()), (w, (w,)), (w, (y[1],)* (1+y[1])),
            (w, () if y[1] else (y[2],)))


def test(p):
    prob = Z
    score = [Z,Z]
    var = [[Z,Z],[Z,Z]]
    hess = [[Z,Z],[Z,Z]]
    grouped = defaultdict(lambda: [Z,Z])
    pred_var = actual_var = Z
    for y in product(range(2), repeat=n):
        alloc = record(y)
        assert sum(len(j) for _, j in alloc) == 3
        mass = F(1)
        v = [Z,Z]
        h = [[Z,Z],[Z,Z]]
        dif = [[Z,Z],[Z,Z]]
        pv = Z
        for t, (w,j) in enumerate(alloc):
            c = menu(t, w, j)
            z = F(1) if y[t] else -F(1,2)
            a = sum(ci*pi for ci,pi in zip(c,p))
            r = 1+z*a
            mass *= r*(F(1,3) if y[t] else F(2,3))
            cond = (1+a)/3+(1-a/2)/6
            cond4 = (1+a)/3+(1-a/2)/24
            pv += (cond4-cond**2)*sum(x*x for x in c)**2
            for i in range(2):
                v[i] += z*c[i]/r
                for k in range(2):
                    dif[i][k] += (z*z-cond)*c[i]*c[k]
                    h[i][k] += c[i]*c[k]*(z/r)**2
        prob += mass
        grouped[alloc][0] += mass
        grouped[alloc][1] += mass*dif[0][0]
        pred_var += mass*pv
        actual_var += mass*sum(x*x for row in dif for x in row)
        for i in range(2):
            score[i] += mass*v[i]
            for k in range(2):
                var[i][k] += mass*v[i]*v[k]
                hess[i][k] += mass*h[i][k]
    assert prob == 1 and score == [0,0] and var == hess
    assert 0 < pred_var == actual_var
    assert sum(e for _,e in grouped.values()) == 0
    assert any(e for _,e in grouped.values())
    return len(grouped)


def shared(m):
    # Letter 1 with certainty, true residual zero, random instruction
    # ±1 with equal probability. Reply mean is instruction divided by 8.
    channel = F(1, 8)
    common = (1-channel**2)/m + channel**2
    fresh = F(1, m)
    assert common - fresh == F(m-1,64*m)


if __name__ == "__main__":
    counts = [test((F(i,8), F(j,8))) for i in range(9) for j in range(9-i)]
    for m in (1, 2, 31, 10000):
        shared(m)
    print(len(counts), "input laws,", sum(counts), "path groups, 4 rounding checks")
