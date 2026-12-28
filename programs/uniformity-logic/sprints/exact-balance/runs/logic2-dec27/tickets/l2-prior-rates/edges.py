"""Exact resource checks. No path or acceptance search."""
from fractions import Fraction


def index(R, u, v):
    return ((R**(u+v)).bit_length()-1)//v


def fields(*args):
    return "".join("1"*x+"0" for x in args)


def extremal(k):
    # State 0 is final. Arbitrary extra alphabet symbols are unused.
    return fields(1, 1, k-6, 0)


def scan(k):
    # Copy the two letters and go right. On blank, stay and enter state 1.
    return (fields(2, 1, 3+k-40, 3)
            + fields(0, 0, 1, 1, 2) + fields(0, 0, 2, 2, 2)
            + fields(0, 1, 0, 0, 1))


def exact_boundary(u, v, t):
    assert u >= 1 and v >= 1 and t >= max(40, v)
    R = 1 << (v*t)
    k = u*t
    assert len(extremal(k)) == len(scan(k)) == k
    assert (1 << (v*k)) == R**u < (1 << (v*(k+1)))
    assert index(R, u, v) == (v+u)*t
    assert index(R-1, u, v) == index(R, u, v)-1
    assert index(R+1, u, v) == index(R, u, v)
    assert k*k >= R.bit_length()-1
    r = R-1
    H = 1 << (v*t)
    assert r+1 == H
    # Separate setup from the final source row at an exact power.
    for D in [4, 8, 128]:
        B = D*H
        assert B == D*(r+1) < B+1
        for prep in [1, B//2, 3*B//4]:
            assert prep + D*(r+1) > B
    # Literal loader header alone for a payload containing a q with log q = u*t+2.
    m = u*t+3
    b = 1
    while b*(1 << b) < 2*m+1:
        b += 1
    return (1 << (2*b)) >= (4*R+1).bit_length()-1


def seed_charge(t):
    # r+1=2^t, epsilon=2. No seeds or sample words need to be enumerated.
    R = 1 << t
    r = R-1
    q = 4*R**2
    M = 2*q*q
    m = M.bit_length()-1
    assert 1 << m == M and m == 5+4*t
    assert (2*r+m-1 <= 4*R < 2*r+M-1)
    return R, M, m, 2*r+m-1


def losses():
    for a in [1, 2, 5, 32, 1024]:
        for eta in [Fraction(1, 100), Fraction(1, 3), Fraction(1), Fraction(12*a)]:
            eps = eta/(4*(a+1))
            assert 3*eps < eta and 2*a*eps < eta
        for d in [Fraction(1, 100), Fraction(1, 3), Fraction(100)]:
            beta = d/4
            e = beta/(2*(a+2+beta))
            assert beta < d/3 and 0 < e < 1 and (a+Fraction(3, 2))*e < beta


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    cases = 0
    weak_bound_misses = []
    for u, v in [(1, 1), (1, 16), (3, 7), (7, 2), (12, 1)]:
        for t in range(40, 121):
            if not exact_boundary(u, v, t):
                weak_bound_misses.append((u, v, t))
            cases += 1
    print(cases, "power boundaries and maximal header lengths")
    # The header-only lower bound uses just the raw q field, no frame or table.
    assert weak_bound_misses == [(1, 16, t) for t in range(64, 77)]
    print(len(weak_bound_misses), "early misses of the raw-field lower bound")
    for power in range(4, 100):
        seed_charge(power)
    print("R, sample count, index bits, seed bits at epsilon=2", seed_charge(10))
    for k in range(9, 150):
        assert (1 << (k*k+1)).bit_length()-1 > k*k
    losses()
    print("Fixed tails and strict exponent comparisons passed")
