"""Exact finite controls for the projected-index counterexample."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt


TYPES = ["B", "I", "R", 1, 2, 3, -1, -2, -3]
RAT = F(64, 100)


def prices(D):
    assert isqrt(D)**2 == D
    eps = F(1, D**10)
    q = {i: eps*F(D)**(-i) for i in TYPES[3:]}
    q["R"] = eps
    q["I"] = F(1, D**15)
    q["B"] = 1-sum(q.values())
    assert min(q.values()) > 0

    def target(b):
        a = {i: q[i]*F(100)**i for i in TYPES[3:]}
        a["R"], a["I"], a["B"] = F(74, 100)*eps, q["I"]/b, b*q["B"]
        assert 0 < min(a.values()) and sum(a.values()) < 1
        return a

    def ceiling(a):
        return sum(min(q[i]*q[j], a[i]*a[j]) for i, j in product(TYPES, repeat=2))

    # Bracket the IVT choice from above at much smaller error than the margin.
    wanted = F(3, 5)+eps*eps/isqrt(D)
    lo, hi = F(77, 100), F(78, 100)
    assert ceiling(target(lo)) < wanted < ceiling(target(hi))
    for _ in range(36*D.bit_length()):
        mid = (lo+hi)/2
        if ceiling(target(mid)) > wanted:
            hi = mid
        else:
            lo = mid
    a = target(hi)
    assert wanted <= ceiling(a) < wanted+eps*eps/D

    # Two correlated bits suffice to stress nonmatching cells. Matchings
    # are independent, whereas some other projections are equal or opposite.
    tags = list(product(range(2), repeat=2))

    def label(i, t):
        if i == "I":
            return t
        if i == "B":
            return 0
        if i == "R":
            return t[0]
        return t[int(i < 0)] ^ int(abs(i) == 2)

    def actual(i, j, shared):
        joint = Counter()
        for x, y in product(tags, repeat=2):
            pair = (label(i, x), label(j, y))
            joint[pair] += (1-shared)/16+shared*int(x == y)/4
        return joint

    def counts(i):
        if i == "R":
            return {0: RAT*eps, 1: F(1, 10)*eps}
        return {z: a[i]*F(n, 4) for z, n in Counter(label(i, t) for t in tags).items()}

    def covered(i, j, shared):
        law = actual(i, j, shared)
        return sum(min(p*r, q[i]*q[j]*law[x, y])
                   for x, p in counts(i).items() for y, r in counts(j).items())

    def high(i, j):
        return (isinstance(i, int) and isinstance(j, int) and i+j > 0
                or "I" in (i, j) and "B" not in (i, j))

    kept = F(0)
    for i, j in product(TYPES, repeat=2):
        value = covered(i, j, RAT)
        if not high(i, j):
            assert value == min(q[i]*q[j], a[i]*a[j])
        kept += value
    assert kept > F(3, 5)
    assert sum(covered(i, j, F(0)) for i, j in product(TYPES, repeat=2)) < F(3, 5)
    assert 2*(D+2)/F(D**30) < eps**2/D
    assert q["I"]*q["B"] > eps**2
    print("D", D, "ordered cells", len(TYPES)**2, "shared passes, independent fails")


def masks():
    # Condition on the selected index and value, then enumerate all
    # remaining lists and fresh blocks, including collisions of projected tags.
    alphabet = range(4)
    checked = 0
    for projection in [(0, 1, 2), (0, 1, 0), (0, 1, 1), (0, 0, 1)]:
        groups = range(max(projection)+1)
        for chosen in range(3):
            rows = defaultdict(Counter)
            for W in product(alphabet, repeat=3):
                for V in product(alphabet, repeat=len(groups)):
                    obs = tuple(W[i] ^ V[z] for i, z in enumerate(projection))
                    selected = projection[chosen]
                    assert W[chosen] ^ obs[chosen] == V[selected]
                    for other in groups:
                        if other != selected:
                            rows[W[chosen], obs, other][V[other]] += 1
            for counts in rows.values():
                assert len(counts) == len(alphabet) and len(set(counts.values())) == 1
                checked += 1
    print("Conditional field checks", checked)


def tree(depth):
    # Breadth-first vertices numbered from 1, with directed parent edges.
    n = 2**(depth+1)-1
    colors = {}
    matchings = [[], [], []]
    for u in range(1, 2**depth):
        options = [j for j in range(3) if j != colors.get(u)]
        for v, j in zip((2*u, 2*u+1), options):
            colors[v] = j
            matchings[j].append((u, v))
    assert sum(map(len, matchings)) == n-1
    for edges in matchings:
        assert len({x for pair in edges for x in pair}) == 2*len(edges)
    # Symmetric rank-one moment matrix. Directly test both orientations.
    d = {x: F((x*31+3) % 19, 19) for x in range(1, n+1)}
    energy = F(0)
    for edges in matchings:
        for u, v in edges:
            twice = (d[u]+d[v])*(d[u]-d[v])
            assert twice == d[u]**2-d[v]**2
            energy += twice**2
    levels = [sum(d[i]**2 for i in range(2**j, 2**(j+1)))/2**j
              for j in range(depth+1)]
    step = sum(2**j*(levels[j]-levels[j-1])**2 for j in range(1, depth+1))
    assert max((x-levels[0])**2 for x in levels) <= step <= energy
    print("Tree edges", n-1, "all level controls passed")


if __name__ == "__main__":
    for D in [10**6, 10**8, 10**10]:
        prices(D)
    masks()
    for depth in (3, 8, 12):
        tree(depth)
