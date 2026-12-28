"""Exact finite tests for the fractional-design converse. Run with -B, no -O."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import log2, prod
from pathlib import Path
from subprocess import check_output

from control import matchings


def half_bits(edges):
    endpoints = {v for edge in edges for v in edge}
    return tuple(int(i in endpoints) for i in range(8))


def distances(u, halves):
    # All first scores and distances are multiplied by two.
    return [sum(abs(x-2*y) for x, y in zip(u, half)) for half in halves]


def all_vectors(halves, closed):
    n = 8
    # At t=1/4 each coordinate contributes a factor of at most 5/4.
    # Multiply by 4^8 to make all comparisons integral.
    tests = mass = 0
    for u in product(range(3), repeat=n):
        dist = distances(u, halves)
        weight = sum(1 << (2*n-d) for d in dist)
        bound = prod((1 << (2-x))+(1 << x) for x in u)
        assert weight <= bound <= 5**n
        mass += bound == 5**n
        nearest = Counter(min(dist[i] for i in cell) for cell in closed)
        assert sum(nearest.values()) == 105
        # A fixed half is closed in nine matchings. Check the small-ball
        # union bound and the product estimate separately, for each radius.
        hist = Counter(dist)
        hits = count = 0
        for radius in range(n+1):
            hits += nearest[radius]
            count += hist[radius]
            assert hits <= 9*count
            assert count*(1 << (2*n-radius)) <= weight
            tests += 1
    print("centres", 3**n, "tight full-cube products", mass, "radius checks", tests)


def entropy_power(table):
    # For total mass B, return 2^(B H). All entries are integer weights.
    b = sum(table.values())
    return Q(b**b, prod(w**w for w in table.values()))


def displayed_bits(power, b):
    return round((log2(power.numerator)-log2(power.denominator))/b, 9)


def stochastic(ms, halves, closed):
    # The selector can use the whole matching to choose a closed half.
    # Both early cells have full support. For each early value the late
    # label indexes the chosen half among the possible choices in that cell.
    n = 8
    designs = [(2, 2, 2, 2, 0, 0, 0, 0), (1, 0, 2, 1, 0, 2, 1, 1)]
    ds = [distances(u, halves) for u in designs]
    cm, ca, cy, cma, cmy, cay = [Counter() for _ in range(6)]
    loss = 0
    for m, cell in zip(ms, closed):
        crossing = sum(i < 4 <= j for i, j in m)
        for a, w in enumerate([7-crossing, 1+crossing]):
            assert w > 0
            y = min(cell, key=lambda idx: (ds[a][idx], idx))
            cm[m] += w
            ca[a] += w
            cy[y] += w
            cma[m, a] += w
            cmy[m, y] += w
            cay[a, y] += w
            loss += w*ds[a][y]
    b = sum(cm.values())
    assert b == 840 and Q(ca[1], b) == Q(23, 56)
    assert all(w == 8 for w in cm.values())
    options = [sorted(y for aa, y in cay if aa == a) for a in range(2)]
    assert [len(v) for v in options] == [19, 27]
    assert all(len(v) <= 2**5 for v in options)
    for a, y in cay:
        second = options[a].index(y)
        assert options[a][second] == y
    hm, ha, hy, hma, hmy, hay = map(entropy_power, (cm, ca, cy, cma, cmy, cay))
    imy, ima, hcond = hm*hy/hmy, hm*ha/hma, hay/ha
    assert Q(35, 3)**b <= imy <= ima*hcond
    assert 1 < ima < ha < 2**b
    # Square because loss uses doubled distances. RHS is 2^(2Bn H2(D*)).
    assert hcond**2 <= entropy_power(Counter({0: loss, 1: 2*b*n-loss}))
    print("early probability", Q(ca[1], b), "D*", Q(loss, 2*b*n))
    print("bits I(M;Y), I(M;A), H(A), H(Y|A)",
          *(displayed_bits(x, b) for x in (imy, ima, ha, hcond)))


def prices():
    root = next(p for p in Path(__file__).resolve().parents if (p/"research/board.py").is_file())
    path = Path(__file__).resolve().parent.parent.relative_to(root) / "sb-shared-flip/control.py"
    pin = "15b4630b3f43ce363f7a0a2f74e4962d93e08242"
    source = check_output(["git", "show", f"{pin}:{path}"], cwd=root)
    env = {"__name__": "pinned"}
    exec(compile(source, str(path), "exec"), env)
    sign = env["sign"]
    v, i, e = Q("4.0996537743368"), Q("4.1724557697703"), Q(1, 10**13)
    y = Q("0.149549612556387")
    for inc, wanted in [(0, -1), (e, 1)]:
        assert sign(2*(v+inc), Q("1.5")-y, "0.5") == wanted
        assert sign(2*(v+inc), y, 1) == wanted
        assert sign(2*(i+inc), "1.4", "0.5") == wanted
    assert Q("4.1360547720535") < (v+i)/2 < (v+i)/2+e < Q("4.1360547720537")
    # At r=.49 test H2(1/1200)<.01 by raising to the 1200th power.
    assert 1200**1200 < 2**12 * 1199**1199
    assert (i-v-e)/1200 > Q("0.00006066832")
    print("price signs passed, excess at r=.49 strictly above .00006066832")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    pairs = list(matchings(range(8)))
    ys = sorted({half_bits(edges) for m in pairs for edges in combinations(m, 2)})
    incidence = [tuple(ys.index(half_bits(edges)) for edges in combinations(m, 2))
                 for m in pairs]
    assert len(ys) == 70 and len(pairs) == 105
    assert set(Counter(idx for cell in incidence for idx in cell).values()) == {9}
    all_vectors(ys, incidence)
    stochastic(pairs, ys, incidence)
    prices()
