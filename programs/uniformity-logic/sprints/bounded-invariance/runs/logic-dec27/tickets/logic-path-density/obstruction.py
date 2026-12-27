"""Adverse controls. Use python3 -B obstruction.py in the ticket directory."""
from itertools import combinations, product
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path"))
from groups import graph_slot, slots, sorted_root, spread  # noqa: E402


def star_orbit(u):
    """An actual orbit in the previous ticket's anchored fixed-query code."""
    j = u // 2
    root = sorted_root(u, j, 0)
    orbit = {spread(u, j, root, i) for i in range(comb(u, j))}
    degrees = dict.fromkeys(orbit, 0)
    for rank in range(slots(u, 2, False)):
        plan = graph_slot(u, 2, False, rank)
        if plan is None:
            continue
        a, (b,), (other,) = plan
        assert other == b
        if a in orbit and a != b:
            assert b in orbit and root in (a, b)
            degrees[a] += 1
            degrees[b] += 1
    assert degrees[root] == len(orbit)-1
    assert all(d == 1 for x, d in degrees.items() if x != root)
    return min(degrees.values()), max(degrees.values())


def complementary_cuts():
    # Four points with a spanning tree, center at 1 and three singleton arms.
    # Each of the three extra edges may also be absent.
    tree = [(0, 1), (1, 2), (1, 3)]
    other = [(0, 2), (0, 3), (2, 3)]
    count = 0
    for labels in product(range(1, 4), repeat=3):
        for more in product(range(4), repeat=3):
            plan = list(zip(tree+other, labels+more))

            def hits(s):
                return sum(bool(c & (1 if x in s else 2))
                           for (x, y), c in plan if (x in s) != (y in s))

            def cost(s):
                expected = sum(c.bit_count() for (x, y), c in plan if (x in s) != (y in s))
                assert hits(s) + hits(set(range(4))-s) == expected
                return expected

            assert sum(cost({i}) for i in (0, 2, 3)) <= cost({1}) + 4*sum(bool(c) for c in more)
            count += 1
    return count


def chain_orbit(u):
    """A legal connected comparison chain on the same pure-loop orbit."""
    values = list(combinations(range(u), u // 2))
    edges = list(zip(values, values[1:]))
    part = set(values[:len(values)//2])
    assert sum((x in part) != (y in part) for x, y in edges) == 1
    return len(part)


def near(u, k, upper):
    """Exact inequality for the proposed suffix threshold and 1+upper/1000."""
    n = 1 << (u*u)
    m = factorial(k)
    assert m//k < n <= m
    assert 1000*m < (1000+upper)*n
    # With b <= 4, even a=1/20 fails at this size if the following holds.
    r = (u+1) << (u*u-u)
    if u >= 401:
        assert (n-r-80*r)*m > 40*n*(m-n+r)
    print(f"u={u}, k={k}, 1 <= k!/N < 1+{upper}/1000")


if __name__ == "__main__":
    for u in (2, 3, 4):
        print("prior fixed-query star, u, min/max", u, star_orbit(u))
    print("oriented tests", complementary_cuts())
    print("chain cut with one edge, smaller side", chain_orbit(12))
    for row in [(66, 565, 46), (401, 13138, 25), (625, 29173, 24)]:
        near(*row)
