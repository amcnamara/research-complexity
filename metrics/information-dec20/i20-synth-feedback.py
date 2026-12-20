"""Exact certificates for the common feedback auxiliary obstruction."""
from fractions import Fraction as F


def log_bounds(x):
    """Bound ln(x) for x>=1 by the positive series for 2 atanh(z)."""
    assert x >= 1
    z = (x - 1) / (x + 1)
    n = 48
    lo = 2 * sum(z**j / j for j in range(1, 2*n, 2))
    return lo, lo + 2*z**(2*n+1) / ((2*n+1)*(1-z*z))


def entropy_bounds(x):
    a, b = log_bounds(1/x)
    c, d = log_bounds(1/(1-x))
    e, f = log_bounds(F(2))
    return (x*a+(1-x)*c)/f, (x*b+(1-x)*d)/e


k = 200
t = F(1, k-1)
s = 1-t
a, c = F(1, 150), F(1, 300)
q = [a]*100 + [c]*100
nu = [(1-x)*t for x in q]
assert sum(q) == sum(nu) == 1
wa = sum(nu[:100])
dl, du = log_bounds(1/(1-a))
el, eu = log_bounds(1/(1-c))
p0, p1 = F("0.33296"), F("0.33297")
assert p0 < el/(du+el) < eu/(dl+eu) < p1
b0, b1 = F("0.4444"), F("0.4445")
assert b0 < 1/(wa/p0 + (1-wa)/(1-p1))
assert 1/(wa/p1 + (1-wa)/(1-p0)) < b1
assert (1-p0)*a/(1-a) < t
assert F("0.331") < s*p0 < s*p1 < F(1, 2) < s*(1-p1)
assert s*b1 < b1 < F(1, 2)
ordinary = F("0.9213")
dummy = F("0.9904")
assert max(entropy_bounds(s*p1)[1], entropy_bounds(s*(1-p1))[1]) < ordinary
assert entropy_bounds(s*b1)[1] < dummy
assert F("0.331")*ordinary + F("0.669")*dummy < F("0.968")
assert s*entropy_bounds(b0)[0] > F("0.986")
for size in range(1, k):
    for inside in [0, 1]:
        assert s*F(size-1, k-2) + t*(1-inside) == t*(size-inside)
for i in range(k):
    assert sum(q[j]/(1-q[i]) for j in range(k) if j != i) == 1
    assert sum(nu[j]*q[i]/(1-q[j]) for j in range(k) if j != i) == q[i]
print("398 event cases, 200 blank rows and 200 columns")
print("p in (0.33296,0.33297), b in (0.4444,0.4445)")
print("protocol feedback < 0.968, common auxiliary feedback > 0.986")
