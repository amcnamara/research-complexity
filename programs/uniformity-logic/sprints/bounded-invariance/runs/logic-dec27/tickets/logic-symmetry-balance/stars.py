"""Finite checks on the private-star tests and the probability calculation."""
from itertools import product
from math import factorial


def lengths(q, bits, pad):
    g = 3*q + int(pad) + bits
    guides = g+q+3
    fixed = list(range(3, g+3))
    extra, = [d for d in range(g+3, guides)
              if (1+sum(fixed)+d+guides+guides+1) % q == 0]
    return fixed + [extra, guides, guides+1]


def anchor(neighbors, roles, v):
    """Roles list the primary set and then the indexed partner sets."""
    primaries = roles[0]
    pins = {v} if v in primaries else neighbors[v] & primaries
    if len(pins) != 1:
        return None
    x, = pins
    for role in roles[1:]:
        partners = neighbors[x] & role
        if len(partners) != 1:
            return None
        if any((neighbors[u] & primaries) - pins for u in partners):
            return None
    return x


def test_one(sizes):
    q = len(sizes)
    roles = []
    start = 0
    for size in sizes:
        roles.append(set(range(start, start+size)))
        start += size
    xset = roles[0]
    positions = [(x, y) for x in xset for y in range(len(xset), start)]
    group_count = 0
    for mask in range(1 << len(positions)):
        nb = [set() for _ in range(start)]
        for j, (x, y) in enumerate(positions):
            if mask >> j & 1:
                nb[x].add(y)
                nb[y].add(x)
        # Independent reference: enumerate tuples with exactly the incident
        # edges of an isolated star in the union of all partner blocks.
        exact = {}
        for slot in product(*roles):
            if nb[slot[0]] == set(slot[1:]) and all(nb[z] == {slot[0]} for z in slot[1:]):
                for z in slot:
                    assert z not in exact
                    exact[z] = slot[0]
        observed = [anchor(nb, roles, z) for z in range(start)]
        assert observed == [exact.get(z) for z in range(start)]
        for ok in range(1 << len(xset)):  # arbitrary pass bits at primaries
            good = {x for x in xset if x in exact and ok >> x & 1}
            e = start - q*len(good)
            for p in range(1, q//2+1):
                n = start + 3*q  # an abstract constant contribution at p/q
                b = 3*p + sum(observed[x] in good for role in roles[:p] for x in role)
                assert p*n-q*b == p*e and 2*b <= n
                assert (b*(n-b)*q*q >= n*n*p*(q-p)) == (e == 0)
            group_count += 1
    return group_count


def main():
    for q in range(2, 6):
        cases = 0
        for side in range(1, 4):
            for sizes in product(range(4), repeat=q-1):
                if side*sum(sizes) <= 10:
                    cases += test_one((side,) + sizes)
        print("group size", q, "blocks with primary verdicts", cases)
    for q in range(2, 40):
        for r in range(25):
            for pad in (False, True):
                arms = lengths(q, r, pad)
                assert len(set(arms)) == 3*q+pad+r+3
                assert arms[-1] == arms[-2]+1
                assert (1+sum(arms)) % q == 0
    for n in range(1, 101):
        for b in range(n+1):
            num = 2*b*(n-b)
            assert n*n-2*num == (n-2*b)**2
            assert (2*num == n*n) == (n % 2 == 0 and b == n//2)
            assert num == 2*(n-b)*(n-(n-b))
            assert num*factorial(n-1)**2 == 2*(b*factorial(n-1))*(factorial(n)-b*factorial(n-1))
    # Summing over the graph before taking the nonlinear test fails.
    # Same number of graphs, same true-start total, same pair mass.
    left, right = [0, 3, 3], [1, 1, 4]
    assert sum(left) == sum(right)
    assert sum(b*(6-b) for b in left) == sum(b*(6-b) for b in right)
    assert left.count(3) == 2 and right.count(3) == 0
    print("1900 arm choices, densities through 100, moment comparison passed")


if __name__ == "__main__":
    main()
