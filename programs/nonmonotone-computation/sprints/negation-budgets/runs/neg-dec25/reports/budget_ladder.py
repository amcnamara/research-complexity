"""Arithmetic controls for the hour-two comparison. No circuit search."""
from math import ceil, exp, floor, isclose, log, log1p


def radix(p, d, source, target):
    copies = target * (2**p - 1) + 1
    capacity = source * (2**(p+d) - 1)
    b = 1 + capacity // copies
    assert (b-1)*copies <= capacity < b*copies
    return b


def integer_cases():
    tested = 0
    for p in range(33):
        for d in range(1, 17):
            for source, target in ((1, 1), (1, 3), (3, 1), (3, 3)):
                b = radix(p, d, source, target)
                if source == target == 1:
                    assert b == 2**d
                if source == target == 3:
                    assert b >= 2**d + 1
                if (source, target) == (1, 3):
                    assert (b == 1) == (p >= 1 and d == 1)
                tested += 1
    return tested


def schedules():
    # x=log L, dlog=log(L/W^theta).  Stay in log coordinates.
    # Alternate long and short steps, including jumps in p.
    tested = 0
    for x0 in (8, 16, 64, 128):
        for theta in (1, 1/32):
            for rho in (.995, .99):
                for mode in range(4):
                    x = dlog = x0
                    lw = 0.0
                    i = 0
                    while dlog > -log(x0):
                        p = 0 if i % 3 == 0 else min(200, ceil(x))
                        d = (1, max(1, floor(x**.5)), ceil(x), 1 if i % 2 else ceil(x))[mode]
                        # Avoid large integers for the exact doubling law.
                        lb = d * log(2) if d > 1024 else log(radix(p, d, 1, 1))
                        z = theta * lb
                        inc = log(rho) - log1p(z/x)
                        new = x + z + inc
                        assert z + inc > 0
                        assert new * exp(inc) <= rho*x*(1+1e-12)
                        x = new
                        lw += lb
                        dlog += inc
                        i += 1
                        assert isclose(x, theta*lw + dlog, rel_tol=1e-10, abs_tol=1e-8)
                        assert i < 50000
                    assert dlog <= -log(x0)
                    assert log(x) + dlog <= log(x0) + x0 + i*log(rho) + 1e-7
                    tested += 1
    return tested


def scores():
    # Check local OR composition and cyclic tables even at capacity.
    from itertools import product
    count = 0
    for u, v in product(range(64), repeat=2):
        def combine(a, b):
            return 2*(a//2+b//2)+max(a % 2, b % 2)
        assert combine(u, v) <= min(combine(u+1, v), combine(u, v+1))
        assert combine(u, v) % 2 == ((u % 2) or (v % 2))
        count += 1
    for width in range(257):
        tables = []
        for phase in range(3):
            table = [0]
            for j in range(width):
                table.extend(((1, 0), (0, 0), (1, 1))[(j+phase) % 3])
            table.append(1)
            assert sum(a > b for a, b in zip(table, table[1:])) <= (width+2)//3
            tables.append(table)
        for j, col in enumerate(zip(*tables)):
            assert col.count(j % 2) >= 2
            count += 1
    return count


if __name__ == "__main__":
    print("budget and format choices", integer_cases())
    print("schedules", schedules())
    print("scores and positions", scores())
