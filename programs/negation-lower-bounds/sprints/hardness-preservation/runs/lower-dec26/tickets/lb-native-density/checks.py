"""Independent finite support comparisons for the star projection."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def host_terms(h, edges):
    # List the certificate supports on the original, unpruned host.
    return [
        frozenset(enumerate(perm)) for perm in permutations(range(h))
        if all((i, j) in edges for i, j in enumerate(perm))
    ]


def supports(h, edges, selectors, panels, odd, fault=""):
    matchings = host_terms(h, edges)
    live = sorted(set().union(*matchings))
    centers = [("S", i) for i in range(selectors)]
    leaves = [("L", j, x, y) for j in range(panels) for x, y in live]
    core = centers + leaves
    # Choose the length with two unused vertices. Odd and even use the
    # same core. An extra-filler fault steals one of the unused vertices.
    v = 2 * (len(core) - h - 1 + 2) + odd
    k = (v + 1) // 2
    u = k - h - 1 + (fault == "padding")
    fillers = [("F", i) for i in range(u)]
    vertices = core + fillers + [("Z", i) for i in range(v - len(core) - u)]
    assert u >= 0 and len(vertices) == v and k >= 2
    names = list(product(range(selectors), range(panels), live))
    addr = {name: 1 << i for i, name in enumerate(names)}

    def label(a, b):
        # -1 is absent, 0 fixed present, otherwise one bit in the support.
        if b[0] == "Z":
            return -1
        if b[0] == "F":
            return 0
        if b[0] == "S":
            return 0 if fault == "selectors" else -1
        _, panel, row, partner = b
        if a[0] == "S":
            return addr[a[1], panel, (row, partner)]
        _, other, x, y = a
        good = ((panel == other or fault == "panels")
                and (row != x or fault == "rows")
                and (partner != y or fault == "partners"))
        return 0 if good else -1

    pairs = {(a, b): label(a, b) for a, b in combinations(vertices, 2)}
    assert len(pairs) == comb(v, 2)
    assert Counter(z for z in pairs.values() if z > 0) == Counter(addr.values())
    # The actual target is k. The universal filler vertices can be inserted
    # into every core choice, and isolated vertices cannot be used.
    got = set()
    for chosen in combinations(core, k - len(fillers)):
        required = 0
        for edge in combinations(chosen, 2):
            required |= pairs[edge]
            if required < 0:
                break
        if required >= 0:
            got.add(required)
    wanted = {
        sum(addr[i, j, e] for e in term)
        for term in matchings for i in range(selectors) for j in range(panels)
    }
    return got, wanted, addr


def run():
    passed = redundant = 0
    for h in (1, 2, 3):
        full = list(product(range(h), repeat=2))
        for bits in range(1 << len(full)):
            edges = {e for i, e in enumerate(full) if bits >> i & 1}
            if not host_terms(h, edges):
                continue
            for odd in (0, 1):
                got, wanted, addr = supports(h, edges, 2, 2, odd)
                assert got == wanted
                used = {e for _, _, e in addr}
                assert h <= len(used) <= 3 * h
                redundant += len(used) < len(edges)
                passed += 1
    edges = set(product(range(2), repeat=2))
    got, _, addr = supports(2, edges, 2, 2, 0)
    for mask in range(1 << len(addr)):
        observed = any(mask & term == term for term in got)
        expected = any(
            (mask >> start) & 9 == 9 or (mask >> start) & 6 == 6
            for start in (0, 4, 8, 12)
        )
        assert observed == expected
    faults = {
        "panels": [(0, 0, (0, 0)), (0, 1, (1, 1))],
        "selectors": [(0, 0, (0, 0)), (1, 0, (0, 0))],
        "rows": [(0, 0, (0, 0)), (0, 0, (0, 1))],
        "partners": [(0, 0, (0, 0)), (0, 0, (1, 0))],
        "padding": [],
    }
    for odd, fault in product((0, 1), faults):
        got, wanted, addr = supports(2, edges, 2, 2, odd, fault)
        mask = sum(addr[x] for x in faults[fault])
        assert any(mask & term == term for term in got)
        assert not any(mask & term == term for term in wanted)
    print("host/parity comparisons", passed, "with pruning", redundant)
    print("truth rows", 1 << len(addr), "explicit fault witnesses", 2 * len(faults))


def counts():
    cases = 0
    for v in list(range(12, 1001)) + [2**r + i for r in range(10, 100) for i in (-1, 0, 1)]:
        n = comb(v, 2)
        k = (v + 1) // 2
        for q in range(n.bit_length() + 1):
            h = min(v // 12, n // (96 * 2**q))
            if not h:
                continue
            a, t = v // 4, v // (12 * h)
            assert a * t >= 2**q
            assert k >= h + 1 and a + 3*h*t + k - h - 1 <= v
            assert a * t * 3*h <= n
            assert a * t * 96*h >= n
            cases += 1
    print("integer capacities", cases)


if __name__ == "__main__":
    run()
    counts()
