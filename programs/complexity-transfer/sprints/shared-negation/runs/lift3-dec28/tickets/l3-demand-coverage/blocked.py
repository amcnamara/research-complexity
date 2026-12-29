"""Bit flags, silence, literal window and arithmetic tests only."""
from itertools import product
from math import isqrt


def replies():
    # One-bit labels.  For injective fibers one of e or e+label
    # is constant. Accept either partial set of a true summand.
    cases = full = missing = relaxed = 0
    for u, a, b in product(range(2), repeat=3):
        def words(c):
            return [(z, c ^ (u & z)) for z in range(2)]
        for lhs, rhs, target in product(range(4), range(4), range(2)):
            A = [w for j, w in enumerate(words(a)) if lhs >> j & 1]
            B = [w for j, w in enumerate(words(b)) if rhs >> j & 1]
            def test(bit, f):
                return any((x ^ y ^ (f & (i ^ j ^ target))) == bit
                           for i, x in A for j, y in B)
            ans = {bit for bit in range(2) if all(test(bit, f) for f in range(2))}
            true = a ^ b ^ (u & target)
            assert ans <= {true}
            cases += 1
            missing += not ans
            if lhs == rhs == 3:
                assert ans == {true}
                full += 1
            relaxed += test(1-true, 1-u)
    return cases, full, missing, relaxed


def decoder():
    # Distance >= 2b. Silence can only decrease wrong-message agreement.
    count = 0
    for b in range(2, 33):
        for faults in range(b):
            for distance in range(2*b, 16*b+1):
                assert 16*b-distance+faults < 15*b+1 <= 16*b-faults
                count += 1
        for h in range(1, 9):
            assert (b**h-1)//b < b**(h-1)
    return count


def windows():
    checks = 0
    for s in range(1, 17):
        for r in range(8*s+3):
            extra = set(range(r+8*s+1, r+9*s+1))
            assert len({(z-1)//s for z in extra}) <= 2
            for j, jump in product(range(1, s+1), range(2)):
                left, right = r-8*s, r+8*s+j
                assert left <= r+jump-8*s < r+jump+8*s+j-1 <= right
                checks += 1
    return checks


def prices():
    checks = 0
    for ell in range(16, 401):
        for n in (2 << ell, 32 << ell):
            u = (n+1).bit_length()
            b = isqrt(u-1)+1
            h, s = 0, 1
            while (s*b)**2 <= n:
                s *= b
                h += 1
            p = (16*b)**h
            F = ((16*n+s-1)//s) | 1
            assert s*s <= n < (s*b)**2
            assert F*s >= 16*n and p == 16**h*s
            assert (n**3*s + n**4//s)**2 <= (b+1)**2*n**7
            assert 2*F <= 34*n//s+2
            checks += 1
    return checks


if __name__ == "__main__":
    print("reply patterns, exact pairs, silence, wrong relaxed signs", replies())
    print("distance comparisons", decoder())
    print("literal windows", windows())
    print("block scales", prices())
