"""Local consistency on the nine scalars of the three-type Latin example."""
from itertools import combinations


def sites(u):
    return [i for i in range(9) if u >> i & 1]


def run():
    # Variable type h, variable index a. Exactly one neighbor in each check type i.
    rows = [sum(1 << (3*i+(a+h*i) % 3) for i in range(3))
            for h in range(3) for a in range(3)]
    charge = 3
    pencil = 0
    for row in rows:
        if row & charge:
            pencil ^= row
    assert pencil == charge
    assertions = [(row, 0) for row in rows] + [(charge, 1)]
    domains = {}
    extensions = 0
    for d in range(4):
        for xs in combinations(range(9), d):
            u = sum(1 << i for i in xs)
            equations = [(r, b) for r, b in assertions if r & u == r]
            assert len(equations) <= 1
            domains[u] = {x for x in range(512) if not x & ~u and all(
                (r & x).bit_count() % 2 == b for r, b in equations)}
            assert domains[u]
            for i in xs:
                v = u ^ (1 << i)
                assert {x & v for x in domains[u]} == domains[v]
                extensions += 1
    # All homogeneous solutions are type constants. Check how many coordinates
    # simple two-known propagation needs, even given the exact equality wires.
    homogeneous = [x for x in range(512)
                   if all((x & r).bit_count() % 2 == 0 for r in rows)]
    assert len(homogeneous) == 4
    assert all((x & charge).bit_count() % 2 == 0 for x in homogeneous)
    complete = []
    for seed in range(512):
        s = seed
        for _ in range(9):
            for r in rows:
                if (r & s).bit_count() >= 2:
                    s |= r
        if s == 511:
            complete.append(seed.bit_count())
    print("scopes", len(domains), "extensions", extensions, "homogeneous", len(homogeneous),
          "minimum generating seeds", min(complete))


if __name__ == "__main__":
    run()
