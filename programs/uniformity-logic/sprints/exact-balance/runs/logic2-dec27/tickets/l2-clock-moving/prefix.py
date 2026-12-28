"""Prefix charge and window controls using arithmetic and supplied jump sets."""

from bisect import bisect_right
from fractions import Fraction
from itertools import product
from math import isqrt


def unary(i):
    return "1"*i + "0"


def table(alphabet, reject):
    # Two states and two tapes. Reading blank accepts, unless the final
    # row tries to exit the half-line on the stationary second tape.
    rows = [(0, 0, i, i, 2, 0, 0, 1) for i in (1, 2)]
    rows.append((0, 1, 0, 0, 1, 0, int(reject), int(not reject)))
    return "".join(map(unary, (2, 2, alphabet, 3, *sum(rows, ()))))


def waiting(e, r, H):
    nums = [len(x) for x in e.split('0')[:-1]]
    assert nums[0:2] == [2, 2] and nums[2] >= 3 and nums[3] == 3
    assert len(nums) == 4+3*8 and e.endswith('0')
    for j in (0, 1):
        i = j+1
        assert nums[4+8*j:12+8*j] == [0, 0, i, i, 2, 0, 0, 1]
    assert nums[-8:-2] == [0, 1, 0, 0, 1, 0]
    assert nums[-2] in (0, 1) and sum(nums[-2:]) == 1
    return H >= r+1 and nums[-1] == 1


def S(i, c, d):
    return 2*c*(2*i+4+(i+2)**d)**2


def positions(e, r, a):
    prefix = "1"+unary(len(e))+e+unary(r)
    start = int(prefix, 2) << (r+a)
    return [start+((i+1) << a)-1 for i in range(1 << r)]


def windows():
    last = counts = moves = 0
    for alph, r, a, c, d in product((3, 4, 7), range(1, 10), range(0, 7),
                                     (1, 5), (1, 2)):
        yes, no = table(alph, False), table(alph, True)
        k = len(yes)
        assert k == len(no) and int(yes, 2)+2 == int(no, 2)
        H = 1 << a
        assert not waiting(no, r, H)
        if not waiting(yes, r, H):
            continue
        last += H == r+1
        ell = 2*k + 2*r + a + 2
        J = 1 << ell
        G = J**(2*d-1)
        D = 1 << (ell-2*k-1)
        A = int("1"+unary(k)+yes, 2)*D
        step = lambda i: S(i, c, d)
        pts = positions(yes, r, a)
        alt = positions(no, r, a)
        assert alt == [x+2*D for x in pts]
        # Include adjacent candidate jumps even when syntactically impossible.
        for j, addr in enumerate((pts, alt)):
            u, v = addr[0], addr[-1]
            extra = (u-1, v+1)
            true = sorted(map(step, pts+list(extra)))
            pred = sorted(map(step, alt+list(extra)))
            width = G//4
            for z in (0, width//2, width-1):
                x = step(u)-width+z
                y = step(v)+z
                assert step(u-1) < x < step(u) <= step(v) <= y < step(v+1)
                assert bisect_right(true, y)-bisect_right(true, x) == (1-j)*len(pts)
                assert bisect_right(pred, y)-bisect_right(pred, x) == j*len(pts)
                counts += 1
        # At the mixed windows include every other possible data length.
        rest = []
        for t in range(r+1+a//2):
            b = 2*r+a-2*t
            if t != r and waiting(yes, t, 1 << b):
                rest.extend(positions(yes, t, b))
        true = sorted(map(step, pts+rest))
        pred = sorted(map(step, alt+rest))
        for z in (0, D*G//8, D*G//4-1):
            assert bisect_right(true, step(A)+z) == 0
            x, y = step(A+D)+z, step(A+3*D)+z
            assert bisect_right(true, x)-bisect_right(pred, x) == len(pts)
            assert bisect_right(true, y) == bisect_right(pred, y) == len(true)
            assert (step(A+2*D)+z) < min(map(step, alt))
            moves += 1
    print("inner pairs, mixed shifts, inclusive deadlines", counts, moves, last)


def clips():
    count = 0
    for uc, vc in product(range(-2, 6), repeat=2):
        pred = [min(3, max(0, m)) for m in (uc, vc)]
        seq = [int(i < b) for b in pred for i in range(3)]
        for actual in product(range(2), repeat=6):
            td = [sum(actual[:3]), sum(actual[3:])]
            err = sum(abs(a-b) for a, b in zip(pred, td))
            assert err <= abs(td[0]-uc)+abs(td[1]-vc)
            for i in range(7):
                assert abs(sum(seq[:i])-sum(actual[:i])) <= err + (3 if i%3 else 0)
                count += 1
    print("cell prefix cuts", count)


def shifts():
    # With a moving address one call per a visits each r at most once.
    # Later horizon contributions use a summable kernel.
    checks = delays = 0
    for p in (2, 4, 6, 10):
        for ell in range(1, 41):
            charge = 0
            for m in range(96):
                h = p*ell + m
                u = Fraction(p+m, 1 << (m//(2*p)))
                assert Fraction(h, ell) <= (u * (1 << (m//(2*p))))**2
                charge += u
                delays += 1
            assert charge <= 16*p*p-2*p
        for n in range(1, 10):
            N = 1 << n
            e = table(3+isqrt(n), False)
            for k, a in product((len(e), len(e)+1), range(2*n+4)):
                bands = {p*(2*k+2*r+a+2)+11 for r in range(N, 2*N)}
                assert len(bands) == N
                checks += N
    print("horizon shifts, delays", checks, delays)


if __name__ == "__main__":
    windows()
    clips()
    shifts()
