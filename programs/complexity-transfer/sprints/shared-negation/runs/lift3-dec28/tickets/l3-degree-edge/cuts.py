"""Finite stress tests for physical cuts and exact rational gate prices."""
from fractions import Fraction
from math import factorial
from sorter import terminal_bound


def fragments(s, lengths, phases):
    """Each pair describes one consecutive run of link slots and its
    offset within the four requests of its first isolated filler."""
    assert sum(lengths) == s
    eligible = [max(0, (run - (-phase) % 4) // 4) for run, phase in zip(lengths, phases)]
    if s <= 26:
        return [], 0
    if s <= 32:
        assert max(eligible) >= 2
        return [8], 1
    units = (s-22+3)//4
    assert sum(eligible) >= units
    chunks, pieces = [], 0
    for size in eligible:
        take = min(units, size)
        units -= take
        pieces += int(take > 0)
        while take:
            chunks.append(min(take, 7) * 4)
            take -= min(take, 7)
    assert not units
    return chunks, pieces


def replay():
    tests = 0
    for d in range(3, 27):
        b = 26//d
        assert 14 <= b*d <= 26
        assert b*d+4 <= 30 and 11*4 <= 4*b*d
    for s in [*range(27, 130), 214, 215, 216, 255, 256, 511, 512]:
        for first in range(s+1):
            for x in range(4):
                for y in range(4):
                    chunks, pieces = fragments(s, (first, s-first), (x, y))
                    tests += 1
                    assert all(4 <= a <= 28 and a % 4 == 0 for a in chunks)
                    frame = s - sum(chunks) + 2*pieces + 4
                    assert frame <= 30
                    extra = frame + sum(a+2 for a in chunks) - s
                    assert 11*extra <= 4*s
                    assert 11*(len(chunks)+1) <= s
                    if s >= 48:
                        assert 14*extra <= s+149
                        assert 28*len(chunks) <= s+36
    return tests


def controls():
    f = Fraction
    # Replace q by a smaller fixed lower bound only in error estimates.
    q = 1 << 40
    B = 1 << 24
    eps = f(1, 10**6)
    # Guest deficit above guest size <= v/q, links <= v/(80 q^2),
    # n*(J+3) <= 1001 v/(40 q^3), and <= v/3750 cycles.
    for w, batch in [(1, B), (2, 1)]:
        err = 1000*w*(f(2, 80*q*q) + f(2*1001*batch, 40*q**3)) + f(2, q)
        if w == 1:
            err += 1000*f(6, 3750 * B)
        assert err < eps / 2
    assert f(8, 10*11*1000) < f(1, 13500)
    assert f(15, 14) + f(11, 215) <= f(1123, 1000)
    assert f(2, 10*214+15) > f(9, 10000)
    assert f(8, 10)*f(15, 11) + eps < f(9000, 8192)
    # The largest normalized costs in the two halves of the envelope.
    x = f(9, 10000)
    offset = f(2443, 4000)
    old = (f(4, 5) - f(3, 5)*x + eps)/8
    new = (2*x + f(1123, 1000)*(f(4, 5)-f(8, 5)*x) + eps)/9
    assert max(old, new) * 16384 * offset < 1000
    assert f(75, 128) < f(625, 1024) < offset
    active = f(terminal_bound(30), factorial(8)*(16*13500)**8)
    internal = f(2**80, (16*13000)**8)
    assert active + internal < f(98, 1000)
    singleton = f(2**16 * (1+9*4*4)**4, 4*factorial(7)*16**8)
    singleton += f(terminal_bound(4), factorial(8)*16**8)
    assert singleton < f(337, 1000)
    # 2^(8q)-1 is inconvenient to materialize. Compare exponents.
    assert 8*(1 << 32784)-1 > 16+8*(12+5*32784)
    assert f(2**16 * (1+9*30*4)**4, 1) < 2**80
    return old, new, active+internal, singleton


if __name__ == "__main__":
    print("arc placements", replay())
    print("selector rates and total leading bound", list(map(float, controls())))
