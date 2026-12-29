"""Check the finite start and the induction inequalities for three symbols."""
from fractions import Fraction as F
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

from check import graph_cover

GRAPHS = {
    10: [574, 817, 425, 149, 843, 71, 176, 76, 22, 19],
    11: [830, 1329, 1705, 149, 1355, 71, 1200, 1100, 531, 1285, 726],
    12: [830, 1329, 3753, 2197, 3403, 2119, 3248, 3148, 2579, 3333, 2774, 2044],
    13: [830, 5425, 7849, 6293, 3403, 6215, 3248, 3148, 2579, 3333, 2774, 2044, 46],
}


def certify(k):
    # Expand every indicated box and mark index coverage in base three.
    graph = GRAPHS[k]
    assert len(graph) == k
    assert all((m >> j & 1) == (graph[j] >> i & 1) and not (m >> i & 1)
               for i, m in enumerate(graph) for j in range(k))
    centres = list(graph_cover(graph))
    flags = bytearray(3**k)
    for row in centres:
        indices = [0]
        for digit in row:
            indices = [3*i+b for i in indices for b in range(3) if b != digit]
        for i in indices:
            flags[i] = 1
    assert all(flags)
    return len(centres)


T = F(353, 200)
RHO = F(3, 2)
LAMBDA_FLOOR = F(712, 1000)
D = 24
END = 4600


def entropy_constants():
    # e^x exceeds this truncated positive series for x > 0.
    for x, goal in [(F(1099, 1000), 3), (F(406, 1000), RHO)]:
        total = term = 1
        for i in range(1, 16):
            term *= x/i
            total += term
        assert total > goal


def power_up(x):
    # Upper bound x^alpha for 0 <= x <= 1. Round x^(2709/1000) up.
    assert 0 <= x <= 1
    unit = 100000
    t = x**2709 * unit**1000
    lo, hi = -1, unit
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**1000 >= t:
            hi = mid
        else:
            lo = mid
    return F(hi, unit)


def column(x, z):
    h = 1-x
    return max(power_up(z), F(27, 16)*z**4,
               power_up(min(z, h+F(1, 20)))/LAMBDA_FLOOR,
               (2*power_up(max(0, z-h)) +
                power_up((z+min(z, h))/2))/LAMBDA_FLOOR)


def endpoints():
    assert RHO**2709 < 3**1000 and RHO**271 > 3**100
    assert (T/2)**271 > LAMBDA_FLOOR**100
    assert (F(4, 3)/T)**129 < LAMBDA_FLOOR**100
    x = F(7, 20)
    assert 4*power_up(x)/x < LAMBDA_FLOOR
    assert 2*power_up(x)+power_up(1-x/2) < LAMBDA_FLOOR
    for x in [F(7, 20), F(1, 2), F(21, 40), F(61, 100)]:
        bound = 2*column(x, x) + column(x, 1-x/2)
        assert bound < 1
        print("Column endpoint and rational upper bound:", x, bound)


def table():
    with TemporaryDirectory() as temp:
        binary = Path(temp)/"ternary"
        source = Path(__file__).with_suffix(".cpp")
        run(["clang++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror",
             "-fno-sanitize-recover=all", "-fsanitize=undefined",
             str(source), "-o", str(binary)], check=True)
        rows = check_output([str(binary)], text=True).splitlines()
    assert len(rows) == END
    full, limited = [0], [[0]*(D+1)]
    for line in rows:
        m, u, *b = map(int, line.split())
        assert len(b) == D+1 and len(full) == m
        assert b == sorted(b, reverse=True) and b[0] <= u
        full.append(u)
        limited.append(b)
    return full, limited


def base(full, limited):
    # All uses of fractional powers have base at least one here.
    for m in range(230, END+1):
        assert full[m]**1000 * 353**2709 <= (200*m)**2709, m
    for m in range(800, END+1):
        for d, s in enumerate(limited[m]):
            if d < D and s * 353**4 * 27**d <= (200*m)**4 * 16**d:
                continue
            assert s**1000 * 2**2709 <= m**2709, (m, d)
            break  # Later bounds are nonincreasing in d.
    for a in range(1, 230):
        assert (4*full[a]*END)**1000 <= a**1000 * (END//2)**2709
    print("Power bound from 230 and quartic bound from 800 through", END)


def slopes(full, limited):
    # k >= 20 uses 2^(k-1) and at least 21 varying positions.
    for k in range(10, 21):
        upper = int(2*RHO**k-1)
        if k in GRAPHS:
            upper = certify(k)
            assert upper == {10: 104, 11: 156, 12: 234, 13: 361}[k]
        slope = F(3**k, upper) if k < 20 else 2**19
        stop = min(END, upper-1)
        assert all(limited[m][k+1] <= slope*m for m in range(1, stop+1))
        assert all(4*full[a] <= slope*a for a in range(1, 7*stop//20+1))
        print("Length, through list size, minimum slope:", k, stop, slope)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this check")
    entropy_constants()
    endpoints()
    full, limited = table()
    base(full, limited)
    slopes(full, limited)
