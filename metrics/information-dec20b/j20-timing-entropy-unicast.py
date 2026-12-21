"""Exact controls for individualized entropy instructions. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import prod

SIGNS = (-1, 1)
alpha = F(1, 2)


def menu_checks():
    """A sign-aligned channel, a concentrated cap, and a costly rare instruction."""
    cases = 0
    for d in range(2, 11):
        cube = list(product(SIGNS, repeat=d))
        for h in range(d+1):
            # With h bits choose a pattern matching the first h signs.
            # Channel bias given letter i>0 is pattern[i]/8, zero for letter 0.
            mean = F(sum((h+sum(s[h:]))**2 for s in cube), len(cube)*64)
            assert mean == F(h*h+d-h, 64)
            assert mean <= d*(h+1)
            cases += len(cube)
        rare = [s == cube[-1] for s in cube]
        energy = sum(d*d if use else sum(s)**2 for s, use in zip(cube, rare))
        assert energy <= d * (len(cube) + d*sum(rare))
        for big in (d, 100*d, d**3):
            # One user with big bits, others empty. The energy is unchanged.
            actual = (d-1)*d + d*d
            assert actual == d * (d-1 + min(big, d))
    return cases


def scalar_estimates():
    """One binary response to d signs is unbiased, including the reference cell."""
    cases = 0
    for d in range(1, 8):
        D = F(d+1)
        p = [F(i+1, (d+1)*(d+2)//2) for i in range(d+1)]
        c = [(-1)**i * F(i+1) for i in range(d+1)]
        means = [(x-c[0])/(2*D) for x in c[1:]]
        value = second = 0
        for z in product(SIGNS, repeat=d):
            weight = prod((1+v*m)/2 for v, m in zip(z, means))
            b = [F(0)] + [alpha * v/4 for v in z]
            for y in SIGNS:
                probs = [(1+y*x)/2 for x in b]
                assert max(probs) <= F(3, 2)*min(probs)
                mass = weight*sum(w*r for w, r in zip(p, probs))
                value += mass*(c[0]+8*D*y/alpha)
                second += mass*(8*D*y/alpha)**2
                cases += 1
        assert value == sum(x*w for x, w in zip(c, p))
        assert second == (8*D/alpha)**2
    return cases


def adaptive_scores():
    """Full path score variance versus sum of fresh conditional scores."""
    leaves = 0
    for d in range(1, 6):
        for sig in product(SIGNS, repeat=d):
            # Offset by a common scalar times the signs, without 1/sqrt(n).
            mass = [F(3+s, 64) for s in sig]
            paths = [(F(1), F(0), ())]
            energy = 0
            for t in range(5):
                nxt = []
                for weight, score, history in paths:
                    pattern = [history[i % t] if t else (-1)**i for i in range(d)]
                    for y in SIGNS:
                        v = [F(y*a, 8) for a in pattern]
                        r = 1+sum(a*b for a, b in zip(mass, v))
                        assert F(1, 2) <= r <= 2
                        inc = sum(a*b for a, b in zip(sig, v))/r
                        new = weight*r/2
                        nxt.append((new, score+inc, history+(y,)))
                        energy += new*inc**2
                paths = nxt
                assert sum(w for w, _, _ in paths) == 1
                assert sum(w*u for w, u, _ in paths) == 0
                assert sum(w*u*u for w, u, _ in paths) == energy
                leaves += len(paths)
    return leaves


if __name__ == "__main__":
    print("menu directions", menu_checks())
    print("randomized instruction/reply pairs", scalar_estimates())
    print("adaptive transcript prefixes", adaptive_scores())
