"""Finite rational controls for signed screening, renorming and deployment."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

REPAIR = Path(__file__).resolve().parents[1] / "information-dec20" / "i20-rank-repair.py"
compile_signed = run_path(str(REPAIR))["compile_signed"]
ZERO, ONE = F(0), F(1)


def diag(d):
    return tuple(tuple(v if i == j else ZERO for i, v in enumerate(d))
                 for j in range(len(d)))


def total_variation_bound(diagonals, t):
    """The augmented table of (2). Its total signed mass equals one."""
    k = len(diagonals[0])
    basic = [tuple(F(i == j) for i in range(k+1)) for j in range(k+1)]
    start = [tuple((s*x,) for x in v) for v in basic[:-1] for s in (-1, 1)]
    start.append(tuple((x,) for x in basic[-1]))
    interior = [diag(a+(ZERO,)) for a in diagonals] + [diag(basic[-1])]
    last = [(v,) for v in basic]
    _, _, G = compile_signed((ONE,), [start]+[interior]*t+[last], (ONE,), ONE)
    exact = sum(sum(map(abs, col))**t for col in zip(*diagonals))
    assert 1+2*exact <= G <= 2*(1+2*exact)
    passed = G <= 2*(1+4*k*k)
    assert not passed or exact <= 5*k*k
    assert exact > 2*k*k or passed
    return passed


def explosive():
    As = [(F(1, 3), F(s)) for s in (1, 1, -1)]
    assert tuple(map(sum, zip(*As))) == (ONE, ONE)
    assert total_variation_bound(As, 1)
    assert not total_variation_bound(As, 3)
    delta = F(1, 2**160)
    for h in range(6):
        diff = sum(abs(delta*(sign-F(1, 3**h)))
                   for w in product((1, 1, -1), repeat=h)
                   for sign in [(-1)**w.count(-1)])
        assert delta*(3**h-1) <= diff <= delta*(3**h+1)
        assert diff <= F(1, 2**150)
    assert delta*(3**160-1) > 2**90


def repair_test(n, t):
    # Signed rank-one row sums to one but has genuinely negative leaves.
    row = (ONE, t, -t)
    assert total_variation_bound([(a,) for a in row], n)
    # Deliberately unnormalized terminal before (10).
    mass = 1+t
    b = mass*((1+2*t)**n-1) + t
    assert mass > F(1, 2)
    assert (b+abs(mass-1))/mass <= 4*b
    root, sites, G = compile_signed((ONE,), [[((a,),) for a in row]]*n,
                                    (mass/mass,), F(1, 8))
    assert (1+2*t)**n <= G <= F(9, 8)*(1+2*t)**n
    weights = {root: ONE}
    for site in sites:
        nxt = defaultdict(F)
        for i, p in weights.items():
            assert sum(site[i].values()) == 1
            for (a, j), w in site[i].items():
                if a == 0:
                    nxt[j] += p*w
        weights = nxt
    # True comparison law deterministic all-zero.
    tv = 1-sum(weights.values())
    assert 0 <= tv <= 4*b+F(1, 8)
    return len(sites)


def renorm():
    tests = 0
    for n in (1, 2, 3, 9, 24, 96):
        for r in (1, 2, 4):
            for ratio in (ZERO, F(1, 8), ONE, ONE+F(1, 2*n)):
                # Two diagonal coordinates, one decays as the other grows.
                c = 6*r*r
                vals = [ratio**j + F(1, 8)**j for j in range(n+1)]
                assert all(vals[n] <= c*v for v in vals[:-1])
                h = sum(vals[:-1])
                assert sum(vals[1:]) <= (ONE+F(c, n))*h
                assert (ONE+F(c, n))**n <= 4**c
                tests += 1
    return tests


if __name__ == "__main__":
    explosive()
    positions = sum(repair_test(n, F(1, 2**j))
                    for n in (1, 3, 16, 40) for j in (14, 128))
    print("explosive model rejected, positions", positions, "norm controls", renorm())
