"""Finite checks for the lift review. Run with Python 3, no packages."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt


def sets(n, k):
    return [sum(1 << i for i in t) for t in combinations(range(n), k)]


def ideals(n):
    """Index by subset bitmask. One bit of the answer per subset."""
    if n == 0:
        return [0, 1]
    sub = ideals(n - 1)
    return [lo | (hi << (1 << (n - 1)))
            for lo in sub for hi in sub if hi & ~lo == 0]


def worst_loss():
    # Three low zeros, two zeros at the guessed high, two marks.
    # Maximize over ALL antitone acceptance functions at the fixed lift.
    fam = ideals(5)
    assert len(set(fam)) == 7581
    sufficient = [bool(h & 7) and h & 24 == 24 for h in range(32)]
    deficit = sum(1 << h for h in range(32) if not sufficient[h])
    slots = [24 | (1 << i) for i in range(3)]
    assert deficit in fam
    for num, den in [(0, 1), (1, 9), (1, 2), (4, 5), (63, 64), (1, 1)]:
        weight = [num**h.bit_count() * (den-num)**(5-h.bit_count())
                  for h in range(32)]
        assert sum(weight) == den**5
        bad = sum(wt for h, wt in enumerate(weight) if not sufficient[h])
        assert bad == den**5 - (den**3 - (den-num)**3)*num**2
        def gap(f):
            return (3 * sum(wt for h, wt in enumerate(weight) if (f >> h) & 1)
                    - den**5 * sum((f >> s) & 1 for s in slots))
        assert max(map(gap, fam)) == gap(deficit) == 3 * bad

    # Choosing the pivot after success can change its law.
    # At b=1/2 accept precisely if zero 0 stays exposed.
    p = [Q(0)] * 3
    for h in range(1, 8):
        if h & 1 == 0:
            for i in range(3):
                if h & (1 << i):
                    p[i] += Q(1, h.bit_count())
    assert [u / sum(p) for u in p] == [0, Q(1, 2), Q(1, 2)]
    print("distinct ideals", len(fam), "sharp comparisons", 6 * len(fam))


def seeds(d):
    # Uniform on the d fixed highs and the pivot outside them.
    return [(fixed, p) for fixed in sets(2*d, d)
            for p in sets(2*d, 1) if not fixed & p]


def joint_distribution():
    # One seed determines the outputs on ALL bit patterns. Check its
    # induced distribution separately for each pattern.
    d, r, g = 2, 3, 1
    options = seeds(d)
    samples = 0
    for x in range(1 << r):
        joint = Counter()
        for choices in product(options, repeat=r):
            highs = tuple(f | (p if x >> i & 1 else 0)
                          for i, (f, p) in enumerate(choices))
            hidden = tuple(p if not (x >> i & 1) else 0
                           for i, (_, p) in enumerate(choices))
            for marks in sets(2*d, g):
                joint[highs, hidden, marks] += 1
                samples += 1
        a = x.bit_count()
        expected = (comb(2*d, d+1)**a * (comb(2*d, d)*d)**(r-a)
                    * comb(2*d, g))
        assert len(joint) == expected
        assert set(joint.values()) == {(d+1)**a}
        for highs, hidden, marks in joint:
            assert marks.bit_count() == g
            for i, (h, k) in enumerate(zip(highs, hidden)):
                bit = x >> i & 1
                assert h.bit_count() == d + bit
                assert k.bit_count() == 1 - bit and not h & k
    print("joint seed and word pairs", samples)


def guard(y, r, a):
    # Binary AND, OR for every positive threshold in each row.
    bits = [True] + [False] * r
    gates = 0
    for i in range(r):
        for j in range(i+1, 0, -1):
            bits[j] = bits[j] | (bool(y >> i & 1) & bits[j-1])
            gates += 2
    assert bits[a] == (y.bit_count() >= a)
    assert gates == r*(r+1)
    return bits[a]


def completions(r, d, g):
    # Omit the outside constants. Every included pair of rails is tested
    # for domination by the genuine rails of the completed word.
    D = 2*d
    mask = (1 << D) - 1
    variable = r*D + r + D
    allbits = (1 << variable) - 1
    options, reserves = seeds(d), sets(D, g)
    checks = Counter()
    for a in range(r+1):
        dummy = ((1 << (r-a))-1) << (r*D)
        base = r*d + r
        for y in range(1 << r):
            if y.bit_count() > a+g:
                continue
            if not guard(y, r, a):
                checks["guard rejects"] += 1
                continue
            need = a + g - y.bit_count()
            assert 0 <= need <= g
            # Cycle all local placements and reserve patterns. Correlation
            # across groups is harmless for this deterministic check.
            for j in range(max(len(options), len(reserves))):
                pos, neg = dummy, 0
                for i in range(r):
                    fixed, pivot = options[(i+j) % len(options)]
                    pos |= (fixed | (pivot if y >> i & 1 else 0)) << (D*i)
                    neg |= (mask ^ (fixed | pivot)) << (D*i)
                neg |= (((1 << r)-1) << (r*D)) ^ dummy
                reserve = reserves[j % len(reserves)]
                neg |= (mask ^ reserve) << (r*D+r)
                raised = sum((1 << i) for i in
                             [i for i in range(D) if reserve >> i & 1][:need])
                z = pos | (raised << (r*D+r))
                assert pos.bit_count() == base - a + y.bit_count()
                assert z.bit_count() == base + g
                assert pos & ~z == neg & ~(allbits ^ z) == 0
                decoded = sum(1 << i for i in range(r)
                              if ((z >> (D*i)) & mask).bit_count() > d)
                assert decoded == y
                checks["completed"] += 1
                checks["zero raises"] += need == 0
                checks["full raises"] += need == g
    print("template", (r, d, g), dict(checks))


def tail(n, k, b):
    return sum(comb(n, h)*b**h*(1-b)**(n-h) for h in range(k))


def rates():
    # Equality beta(d-1) = 2(g + log(2r/delta)) via delta=2r exp(-m).
    # 2 < e < 3 yields a rational LOWER bound 2r/3^m for delta.
    for v, p in [(32, 4), (45, 4), (63, 4), (48, 5)]:
        V, r = v**p, comb(v, 2)
        N = comb(V, 2)
        g = isqrt((N-1).bit_length()-1)+1
        d = (V//2)//(2*(r+1)*(V-1).bit_length())
        m = (2*r).bit_length()+2
        b = Q(2*(g+m), d-1)
        if (v, p) == (32, 4):
            assert b == Q(38, 25)  # infeasible, even at rate one
            continue
        assert 0 < b <= 1 and 2*r < 2**m and d-1 >= g
        for rate in [b, Q(1)]:
            assert r*tail(d-1, g, rate) <= Q(r, 3**m)
            # Union bound over r-1 low groups and one reserve.
            loss = (r-1)*tail(d, 1, rate) + tail(2*d, g, rate)
            assert loss <= Q(r, 3**m)
        print("equality case v p r d g m beta", v, p, r, d, g, m, b)


if __name__ == "__main__":
    worst_loss()
    joint_distribution()
    completions(6, 2, 1)
    completions(6, 3, 2)
    completions(6, 5, 4)
    rates()
