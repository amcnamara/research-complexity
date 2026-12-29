"""Exact word, sign, normal moment and grid checks for the two controls."""

from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
from subprocess import check_output
from types import ModuleType

M = 65536


def constant(n):
    return max(n, 0), max(-n, 0)


def add(*parts):
    return tuple(map(sum, zip(*parts)))


def multiply(*parts):
    a, b = 1, 0
    for c, d in parts:
        a, b = a*c + b*d, a*d + b*c
    return a, b


def signed(p):
    return p[0] - p[1]


def expansions():
    checks = 0
    for n, u in product(range(1, 7), range(1, 6)):
        for a, b, e, d in product(range(n+1), range(u+1), (0, 1), (1, 3, 7)):
            fast = (a, n-a)
            slow = (b, u-b)
            j = multiply(fast, fast)
            jp = multiply(slow, slow)
            x, y = (2*a-n)**2, (2*b-u)**2
            c = add(constant(1), multiply(constant(8), j), constant(-10*n))
            g = add(constant(1+14*n), multiply(constant(-2), j))
            w = add(constant(1), multiply(constant(2), j))
            f0 = add(multiply(constant(-d*(2*u+1)), c), multiply(constant(-2*e*M*n), jp))
            g0 = add(multiply(constant(d*(2*u+1)), w, c, g), multiply(constant(-2*e*M*n**3), jp))
            assert signed(f0) == -d*(2*u+1)*(1+8*x-10*n) - 2*e*M*n*y
            assert signed(g0) == d*(2*u+1)*(1+2*x)*(1+8*x-10*n)*(1+14*n-2*x) - 2*e*M*n**3*y
            assert sum(f0) == d*(2*u+1)*(1+8*n*n+10*n)+2*e*M*n*u*u
            assert sum(g0) == (d*(2*u+1)*(1+2*n*n)*(1+8*n*n+10*n)*(1+14*n+2*n*n)
                               + 2*e*M*n**3*u*u)
            assert signed(f0) % 2 == signed(g0) % 2 == 1
            assert min(signed(f0), signed(g0)) < 0
            if e and 2*y > d*u:
                assert max(signed(f0), signed(g0)) < 0
            for r in range(9):
                weights = multiply((r, 2), (r, 2), (r, 4), (r, 4))
                p = (multiply(weights, f0), multiply(weights, g0))
                assert [sum(z) for z in p] == [(r+2)**2*(r+4)**2*sum(z)
                                               for z in (f0, g0)]
                assert all(1+2*signed(z) > 0 for z in p) == (r in (2, 4))
                checks += 1
    return checks


def signs():
    count = 0
    seen = set()
    for n in range(1, 24):
        for j in range(10*n+1):
            for e, y, scale in product((0, 1), (Q(0), Q(1, 4*M), Q(1, 2), Q(7)), (Q(2, 3), Q(8, 9), Q(1))):
                f = -(1+8*j-10*n)-e*scale*M*n*y
                g = (1+2*j)*(1+8*j-10*n)*(1+14*n-2*j)-e*scale*M*n**3*y
                if e == 0:
                    assert (f > 0) == (4*j < 5*n)
                    assert (g > 0) == (4*j >= 5*n and j <= 7*n)
                if e and 2*y >= 1:
                    assert f < 0 and g < 0
                assert not (f > 0 and g > 0)
                seen.add((f > 0, g > 0))
                count += 1
    assert len(seen) == 3
    return count


def moments():
    def times(a, b):
        out = [0]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i+j] += x*y
        return out

    def avg(coeffs):
        return sum(x*prod(range(1, 2*i, 2)) for i, x in enumerate(coeffs))

    f = [Q(5, 4), -1]
    g = times([0, -Q(5, 4), 1], [7, -1])
    vals = [avg(p) for p in (f, g, times(f, g), [0]+f)]
    assert vals == [Q(1, 4), 1, Q(35, 4), -Q(7, 4)]
    assert Q(13, 43) < Q(31, 100) < Q(3, 8)
    return vals


def grids():
    # Reuse the pinned full cell enumeration, including the seam biases.
    rev = "a54ece1d11c9afdd03194bd7ff43800f9265cd92"
    path = ("programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/"
            "tickets/bit-minimum-scores/boards_check.py")
    source = check_output(["git", "show", rev+":"+path],
                          cwd=Path(__file__).resolve().parent)
    old = ModuleType("old_seams")
    old.__file__ = str(Path(__file__).resolve())
    exec(compile(source, path, "exec"), old.__dict__)
    return old.seam_tests()


if __name__ == "__main__":
    print("active words and size filter", expansions())
    print("thresholds and ties", signs())
    print("limiting means and fitted weight", moments())
    print("full boards and ordered pairs", grids())
