"""Constant checks for the shift reduction. No graph samples or fitted parameters."""
from fractions import Fraction
from math import exp, log, log1p, sqrt


def grid():
    cases = 0
    for i in range(1, 81):
        u = Fraction(i, 80)
        for j in range(0, 81):
            v = Fraction(j, 80)
            B = v*v/2-max(Fraction(0), 2*v-1)**2/4
            gap = u*u/4-(u-v)**2/2
            assert gap <= B and (gap == B) == (u == min(2*v, 1))
            assert (u-v)**2/2+max(0, v-u/8)**2 >= 49*u*u/192
            cases += 1
    return cases


def plus(x, y):
    # Addition on the logarithmic scale.
    if y == -float("inf"):
        return x
    return max(x, y) + log1p(exp(-abs(x-y)))


def run(w):
    Q = w*(w-1)//2
    L = log(w)**3
    s0 = 3*w//2
    x = sqrt(s0*L)
    mu = s0-x
    q = mu/Q
    B = w//4
    threshold = (L*log(w))**0.25
    lo, hi = s0-B+1, s0+B+1
    mode = int((Q+1)*q)
    assert lo < mode < hi
    log_p = [0.]*(hi-lo+1)
    for j in range(lo, hi):
        log_p[j-lo+1] = log_p[j-lo] + log((Q-j)*q/((j+1)*(1-q)))
    at_mode = log_p[mode-lo]
    # Normalize using the binomial mode. For the two omitted tails
    # monotonicity times the number of points gives an upper bound.
    log_norm = at_mode + log(sum(exp(z-at_mode) for z in log_p))
    omitted = log(Q+1) + max(log_p[0], log_p[-1]) - log_norm
    ans = []
    for r in (0., .5, 2.):
        cdf = -float("inf")
        total = -float("inf")
        for j, lp in enumerate(log_p, start=lo):
            z = j-s0-1
            if r == 0:
                if z < 0:
                    continue
                cdf = 0.
            else:
                y2 = z*z/s0
                log_mass = -(min(y2, threshold**2)+max(0., y2-threshold**2)/r)/2
                cdf = plus(log_mass, cdf)
            total = plus(lp+cdf, total)
        log_prob = total-log_norm-cdf
        assert omitted < log_prob-50
        ans.append(-log_prob/L)
    assert ans[2] < .25 < ans[1] < ans[0]
    return tuple(round(z, 6) for z in ans)


if __name__ == "__main__":
    print("cap and reserve inequalities", grid())
    for size in [1 << 18, 1 << 19, 1 << 20]:
        print(size, "(weight, narrow, wide)", run(size))
