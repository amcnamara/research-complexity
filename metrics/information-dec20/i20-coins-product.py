"""Product price checks. All decision comparisons use integer arithmetic."""
from fractions import Fraction as F
from math import comb, prod, lcm


def power2(e):
    return F(2)**e


def bits(x):
    """Dyadic log2 interval from repeated squaring with outward rounding."""
    assert x > 0
    h = x.numerator.bit_length()-x.denominator.bit_length()
    if x < power2(h):
        h -= 1
    x /= power2(h)
    assert 1 <= x < 2
    unit = 1 << 100
    lo = x.numerator*unit//x.denominator
    hi = lo+1
    for _ in range(36):
        lo, hi = lo*lo//unit, (hi*hi+unit-1)//unit
        h *= 2
        if lo >= 2*unit:
            h += 1
            lo, hi = lo//2, (hi+1)//2
        else:
            assert hi < 2*unit
    return F(h, 2**36), F(h+1, 2**36)


def charges(d, q, k, copies=1):
    # Return ((2^(t a), 2^(t b)), t) for q=j/t.
    j, t = q.numerator, q.denominator
    a = F(d, k)**j
    b = F(d*(d-1), k*(d-k))**j * q**j * (1-q)**(t-j)
    return (a**copies, b**copies), t


def compare(terms):
    # Sign of sum of terms c·cost with integral c and 2^(t·cost)=x.
    scale = lcm(*(t for _, _, t in terms))
    value = prod(x**(coeff*(scale//t)) for coeff, x, t in terms)
    assert value > 1


def witnesses():
    # Six decimals are truncated, not rounded to nearest.
    rows = [(4, F(5, 8), 3, 5, 1296992, 1477829, 180837),
            (20, F(18, 19), 10, 1, 947368, 1527158, 579790),
            (6, F(4, 5), 5, 1, 210427, 1346041, 1135614),
            (6, F(4, 5), 4, 1, 467970, 803584, 335614)]
    labels = []
    for d, q, k, copies, ma, mb, ms in rows:
        (a, b), t = charges(d, q, k, copies)
        for value, displayed in ((a, ma), (b, mb), (b/a, ms)):
            lo, hi = bits(value)
            assert F(displayed, 10**6) <= lo/t <= hi/t < F(displayed+1, 10**6)
        labels += [(a, t), (b, t)]
    da, db, ca, cb, qa, qb, ra, rb = labels
    for plus, minus in [([da], [ca]), ([cb], [db]), ([da, qa], [ca, ra]),
                        ([db, qb], [cb, rb]), ([db, da, da, da], [cb, ca, ca, ca])]:
        compare([(1, *x) for x in plus] + [(-1, *x) for x in minus])
    lo_c, hi_c = bits(cb[0])
    lo_d, hi_d = bits(db[0])
    lo, hi = lo_c/cb[1]-hi_d/db[1], hi_c/cb[1]-lo_d/db[1]
    assert F(4932, 100000) < lo <= hi < F(4934, 100000)
    return float(lo), float(hi)


def envelopes():
    tests = events = 0
    for d, q in [(4, F(5, 8)), (20, F(18, 19)), (6, F(4, 5)), (8, F(1))]:
        for k in range(1, d):
            # Count sets containing x but excluding a given other z.
            assert F(comb(d-2, k-1), comb(d-1, k-1)*(d-k)) == F(1, d-1)
            # A given subset has uniform element posterior at uniform input.
            assert F(k, d*comb(d-1, k-1)) == F(1, comb(d, k))
            tests += 1
        for z in (0, 3):
            raw = [charges(d, q, k)[0] for k in range(1, d)]
            a = [y*x**z for x, y in raw]
            b = [k**(1+z)*(d-k) for k in range(1, d)]
            assert all((x == min(a)) == (y == max(b)) for x, y in zip(a, b))
            if z == 0:
                assert a[d//2-1] == min(a)
            elif d in (4, 6):
                assert a[d-2] == min(a)
        if q == 1:
            continue
        assert 1-q >= F(1, d-1)
        for j in range(d+1):
            # j is the event size. Check the two membership cases exactly.
            probs = [F(j-e, d-1) for e in (0, 1) if 0 <= j-e <= d-1]
            contrib = max(0, max(probs)-(1-q))
            assert 0 <= contrib <= q
            assert all(0 <= p-contrib <= 1-q for p in probs)
            events += comb(d, j)
    return tests, events


def deterministic_tag():
    (a, b), t = charges(8, F(1), 4)
    assert t == 1 and a == 2 and b == F(7, 2)
    # Joint charges for C × Q versus identity × Q, doubled in exponent.
    assert (2*a)**2 < 3**2*2
    assert (2*b)**2 < 3**2*2**3
    assert b/3 == F(7, 6)
    # Uniform binary input, reveal or erasure. Three distinct posteriors.
    joint = [(x, z, F(1, 4)) for x in (0, 1) for z in (x, 2)]
    posterior, h4 = set(), F(1)
    for report in (0, 1, 2):
        p = sum(m for x, z, m in joint if z == report)
        posterior.add(sum(m for x, z, m in joint if x == 0 and z == report)/p)
        h4 *= (1/p)**int(4*p)
    assert posterior == {0, F(1, 2), 1} and h4 == 2**6
    # H(report|input)=1. Thus input witness has both charges one,
    # report witness has wire 1/2 and sum 3/2.
    assert h4/2**4 == 2**2


if __name__ == "__main__":
    deterministic_tag()
    print("Subset sizes and event classes by multiplicity:", envelopes())
    print("Savings interval from rational bounds:", witnesses())
