"""Exhaust the prefix offset decoder and check the spread by exact integration."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import importlib.util

path = Path(__file__).resolve().parents[1] / 'sim-limit-adaptive' / 'switching.py'
spec = importlib.util.spec_from_file_location("adaptive", path)
adaptive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adaptive)


def endpoint(rho, b):
    return tuple(b if v == -1 else v for v in rho)


def ranks():
    # Noncontiguous attainable indices are intentional.
    return (lambda x: 2*x[0]+x[1],
            lambda x: 2*(x[0] or x[3])+(x[1] and x[2]),
            lambda x: 3*(x[0] and x[3]),
            lambda x: int(sum(x) >= 2)+2*int(sum(x) >= 3))


def within_node(t):
    # Width two with two adaptive tests, including dual clauses.
    tests = [(((1, 2), (3,), (1, 4)), 0),
             (((-2, -1), (-3, -4)), 1),
             (((2, 4), (1, 3)), 0),
             (((-1,), (-4, -2)), 1)]
    return (None, tests[t], tests[(t+1) % 4], tests[(t+3) % 4])


def check_offsets():
    checks = skipped = nonzero = 0
    for P in ranks():
        for j in range(1, 5):
            seen = {}
            for rho in product((-1, 0, 1), repeat=4):
                lo, hi = (P(endpoint(rho, b)) for b in (0, 1))
                if hi-lo > 2**j:
                    skipped += 1
                    continue
                for t in range(lo, hi+1):
                    for path in product((0, 1), repeat=4):
                        code = adaptive.encode(within_node(t), rho, path, j)
                        if code is None:
                            continue
                        image = code[0]
                        rep = P(endpoint(image, 0))
                        assert lo <= rep <= hi
                        delta = t-rep
                        assert abs(delta) <= hi-lo
                        key = (delta, code)
                        assert seen.setdefault(key, rho) == rho
                        # The decoder receives only the augmented key.
                        off, old = key
                        recovered = off+P(endpoint(old[0], 0))
                        assert recovered == t
                        assert adaptive.decode(within_node(recovered), old) == rho
                        checks += 1
                        nonzero += int(delta != 0)
    return checks, nonzero, skipped


def ambiguous():
    # Prefix (x0,x1), with the third frozen guard x0 on 01, x1 on 10.
    # The old key alone is identical for two different restrictions.
    x = adaptive.encode((None, (((1,),), 0)), (-1, 1), (0, 1), 1)
    y = adaptive.encode((None, (((2,),), 0)), (1, -1), (1, 0), 1)
    assert x == y and x[0] == (1, 1)
    assert (1-3, x) != (2-3, y)


def integral(i, j, a, b):
    """Integral of p^i(1-p)^j over [a,b]."""
    return sum((-1)**k*comb(j, k)*(b**(i+k+1)-a**(i+k+1))/(i+k+1)
               for k in range(j+1))


def spread():
    tests = 0
    for P, (a, b), theta in product(ranks(), [(F(5, 32), F(7, 32)), (F(0), F(1))],
                                     [F(1, 64), F(1, 8), F(1, 3)]):
        lhs = rhs = 0
        for rho in product((-1, 0, 1), repeat=4):
            z, h, live = map(rho.count, (0, 1, -1))
            mass = theta**live*(1-theta)**(4-live)*integral(h, z, a, b)
            lhs += mass*(P(endpoint(rho, 1))-P(endpoint(rho, 0)))
        for x in product((0, 1), repeat=4):
            h = sum(x)
            l, u = a*(1-theta), b*(1-theta)
            rhs += P(x)*(integral(h, 4-h, l+theta, u+theta)
                         - integral(h, 4-h, l, u))
        assert (1-theta)*lhs == rhs
        assert 0 <= rhs <= theta*3
        tests += 1
    return tests


if __name__ == "__main__":
    ambiguous()
    print("recovered, nonzero offsets, discarded spreads", *check_offsets())
    print("integrated spread identities", spread())
