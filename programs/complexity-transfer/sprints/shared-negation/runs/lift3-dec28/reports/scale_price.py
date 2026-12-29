"""Small structural controls. No asymptotic error claim is tested here."""

from itertools import product


def groups(r, unit, reach, left):
    # Positions are one-based. Groups are numbered starting at zero.
    return set(range(max(0, r-reach)//unit, (r+reach+left+unit-1)//unit))


def strips():
    tested = 0
    for s in (2, 4, 8):
        for depth in (1, 2, 3):
            R = s**depth
            for rank in range(0, 45*R+1, max(1, R//16)):
                for remaining in (1, max(1, R//3), R):
                    for new in (rank, rank+1):
                        low = 32*R
                        old = groups(rank, R, low, remaining)
                        assert groups(new, R, low, remaining-1) <= old
                        assert groups(new, R, low, 0) <= old
                        tested += 1
                if s >= 4 and depth >= 2:
                    t = R//s
                    future = groups(rank, t, 32*t, R)
                    first = min(future)*t+1
                    last = (max(future)+1)*t
                    old = groups(rank, R, 32*R, 0)
                    assert (max(1, first-8*R)-1)//R in old
                    assert (last+8*R-1)//R in old
    return tested


def paths(h):
    # One coarse digit path transports all relative addresses in parallel.
    p = 1 << h
    counts = [[0]*p for _ in range(h+1)]
    for source, target in product(range(p), repeat=2):
        old = source
        for k in range(h+1):
            low = (p >> k)-1
            x = (source & low) | (target & ~low)
            if k:
                assert (x ^ old) in (0, p >> k)
            counts[k][x] += 1
            old = x
        assert old == target
    assert all(c == p for row in counts for c in row)
    return (h+1)*p*p


def ledger():
    # Each component can be lost by a different invocation.
    # Intersection of the reliable sets is the safe through-set.
    checks = 0
    for m in product(range(16), repeat=4):
        dead = m[0] | m[1] | m[2] | m[3]
        assert dead.bit_count() <= sum(v.bit_count() for v in m)
        assert 15 ^ dead == (15 ^ m[0]) & (15 ^ m[1]) & (15 ^ m[2]) & (15 ^ m[3])
        checks += 1
    assert (1 | 2 | 4 | 8) == 15
    return checks


def arithmetic():
    checks = 0
    for s, depth in product((2, 4, 8, 16), range(1, 8)):
        n = s**(depth+1)
        Q = s**depth
        for j in range(1, depth+1):
            R = s**j
            assert (n//Q)*(Q//R)*(n//R)*n*s*R*R == n**3*s
            # Charging a fresh transform of the long input at every leaf
            # exceeds the quadratic budget by the child width.
            if j > 1:
                assert R**2*(R//s) > R**2
            assert (R//s)*s*R == R**2
            checks += 1
    return checks


if __name__ == "__main__":
    print(strips(), sum(paths(h) for h in range(1, 9)), ledger(), arithmetic())
