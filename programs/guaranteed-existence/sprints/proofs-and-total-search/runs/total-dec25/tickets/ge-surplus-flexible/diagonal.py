"""Floating point diagnostics on common boxes. No claim of interval certification."""

from fractions import Fraction
from math import comb, erf, exp, fsum, isclose, log, log1p, sqrt

from exact import hessian


def common(n, d, k, inside=True):
    """The exact formulas for (3) and the weighted integrand in (6).
    There are k positive signs. The collision hole is in the set iff inside.
    Inputs here stay away from zero factors. Group the slots by multiplicity.
    """
    root, lam, t = sqrt(n), d/sqrt(n), d-1
    x = (2*k-n)/n
    v = 1+x
    hj = (1 if inside else -1)-x
    other = [(k-int(inside), 1-x), (n-k-int(not inside), -1-x)]
    sign = (-1)**(n-k)
    # 2 B_j - A + (t/n) D on this diagonal.
    product = sign*exp(fsum((k*log1p(-x), (n-k)*log1p(x), t*log1p(x))))
    old = product*(2/hj-(k/(1-x)-(n-k)/v)/n+t/(n*v))

    def integrand(u):
        values = []
        for freq, ha, A in [(1, hj, 1-1/n), *((count, h, -1/n) for count, h in other)]:
            if not freq:
                continue
            for eta in (-1, 1):
                q = eta*u/root
                shift = q*ha-x
                assert abs(shift) < 1
                coeff = q*A-1/n
                holes_log = fsum((k*log1p(shift), (n-k)*log1p(-shift)))
                holes = [(1, (1+coeff)/(hj+q*ha))]
                holes.extend((count, coeff/(h+q*ha)) for count, h in other)
                for s in (2, 3):
                    # Product times (squared sum of log derivatives minus sum of squares).
                    slots = holes+[(s, A/ha), (d-s, 1/(n*v))]
                    deriv = fsum(count*l for count, l in slots)
                    hess = fsum([deriv*deriv]+[-count*l*l for count, l in slots])
                    weighted = sign*ha**s*exp(holes_log+(d-s)*log1p(x)-lam*u)
                    parity = 1 if s == 2 else eta
                    values.append(freq*parity*weighted*hess*root/(4*n))
        return fsum(values)
    return old, integrand


def simpson(f, lo, hi, steps):
    assert steps > 0 and steps % 2 == 0
    h = (hi-lo)/steps
    return h/3*fsum([f(lo), f(hi)]+[(4 if i%2 else 2)*f(lo+i*h)
                                     for i in range(1, steps)])


def integrate(n, d, k, steps):
    old, f = common(n, d, k)
    lam, width = d/sqrt(n), sqrt(log(log(d)))
    assert lam > width
    # Exchange the integral and the expectation. The survival probability
    # of the truncated endpoint is 1 below lam-width, then a normal tail.
    denom = erf(width/sqrt(6))
    lo, hi = lam-width, lam+width
    first = simpson(f, 0, lo, steps)
    fixed = first+simpson(f, lo, lam, steps)
    tail = simpson(lambda u: f(u)*(1-erf((u-lam)/sqrt(6))/denom)/2, lo, hi, steps)
    return old, old-2*fixed, old-2*(first+tail)


def check_slots():
    cases = 0
    n, d = 3, 4
    m = n+d
    for set_mask in range(1, (1 << n)-1):
        masks = [set_mask]*(m-2)
        _, f = common(n, d, set_mask.bit_count(), bool(set_mask & 1))
        for q in map(Fraction, (0, "1/10", "-1/10", "1/6")):
            h = hessian(masks, n, d, q)
            u = float(q)*sqrt(n)
            target = sqrt(n)/2 * 2**(m-2) * m*(m-1)/comb(m, n) * float(h)*exp(-d*float(q))
            assert isclose(f(u), target, abs_tol=1e-10, rel_tol=1e-10)
            cases += 1
    print(f"rational Hessian comparisons={cases}")


if __name__ == "__main__":
    check_slots()
    # First the centered obstruction, then a near-peak for the new witness.
    for n in (2**10, 2**14, 2**18, 2**22, 2**26):
        d = round(sqrt(n*log(n)))
        for name, k in (("old", round(n/2+d/6)), ("new", round(n/2+d/2))):
            coarse = integrate(n, d, k, 128)
            fine = integrate(n, d, k, 256)
            change = max(abs(a-b) for a, b in zip(coarse, fine))
            assert change < 0.0001
            print(f"n={n} d={d} k={k} {name} centered={abs(fine[0]):.6f} "
                  f"fixed={abs(fine[1]):.6f} averaged={abs(fine[2]):.6f} "
                  f"change={change:.2g}")
