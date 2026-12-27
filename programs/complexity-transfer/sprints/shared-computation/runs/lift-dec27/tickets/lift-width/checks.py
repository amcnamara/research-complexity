"""Finite tests of the width certificate. No search for refutations."""

from collections import Counter
from itertools import product
from math import isqrt


def cubic(q):
    # Cycle edges first, then one matching edge per forward port.
    # The inverse port is four positions away even for a fixed point.
    h = q * q
    cycles = [(8*v + i, 8*v + (i+1) % 8) for v in range(h) for i in range(8)]
    matching = []
    for v in range(h):
        x, y = divmod(v, q)
        targets = [((x + 2*y + a) % q, y) for a in (0, 1)]
        targets += [(x, (y + 2*x + a) % q) for a in (0, 1)]
        for i, (r, s) in enumerate(targets):
            matching.append((8*v + i, 8*(q*r + s) + i+4))
    edges = cycles + matching
    assert len({frozenset(e) for e in edges}) == len(edges) == 12*h
    assert all(u != v for u, v in edges)
    assert Counter(v for edge in edges for v in edge) == {v: 3 for v in range(8*h)}
    return edges


def cut(edges, mask):
    return sum(((mask >> u) ^ (mask >> v)) & 1 for u, v in edges)


def rounding():
    # Single-cycle rounding, including ties and both endpoints.
    cycle = [(i, (i+1) % 8) for i in range(8)]
    for mask in range(256):
        s = mask.bit_count()
        assert min(s, 8-s) <= 2 * cut(cycle, mask)

    for q in (1, 2, 3, 4):
        h = q*q
        edges = cubic(q)
        # Contract the cycles, retaining loops and parallel edges.
        base = [(u//8, v//8) for u, v in edges[8*h:]]
        for mask in range(1 << h):
            s = mask.bit_count()
            assert 9*h*cut(base, mask) >= 8*s*(h-s)
        print("base side", q, "cuts", 1 << h, "loops", sum(u == v for u, v in base))


def smallest():
    edges = cubic(1)
    # Test every vertex support in the first cubic graph.
    cuts = [cut(edges, m) for m in range(256)]
    assert cuts[0] == cuts[255] == 0
    assert cuts[1] == cuts[254] == 3
    for m, c in enumerate(cuts):
        s = m.bit_count()
        assert 160*c >= s*(8-s)
    balanced = min(c for m, c in enumerate(cuts) if 8 <= 3*m.bit_count() < 16)
    assert balanced == 4
    # Charge 1 at vertex zero. Catalogue violated rows for all edge words.
    masks = set()
    for word in range(1 << len(edges)):
        mask = 1
        for i, (u, v) in enumerate(edges):
            if word >> i & 1:
                mask ^= (1 << u) | (1 << v)
        masks.add(mask)
    assert masks == {m for m in range(256) if m.bit_count() % 2}
    print("first graph: balanced cut minimum", balanced, "odd defect sets", len(masks))


def covers():
    # Test the local conversion to resolution, allowing the two children
    # to forget fixed coordinates and to overlap outside the parent.
    cubes = {}
    for pattern in product((0, 1, None), repeat=3):
        clause = frozenset((i+1) * (1-2*b) for i, b in enumerate(pattern) if b is not None)
        cubes[clause] = {x for x in product((0, 1), repeat=3)
                         if all(b is None or x[i] == b for i, b in enumerate(pattern))}
    n_skip = n_split = 0
    for a, b, c in product(cubes, repeat=3):
        if not cubes[a] <= cubes[b] | cubes[c]:
            continue
        if b <= a or c <= a:
            n_skip += 1
        else:
            p, = [v for v in b if -v in c]
            assert abs(p) not in {abs(lit) for lit in a}
            assert (b - {p}) | (c - {-p}) <= a
            n_split += 1
    assert (n_skip, n_split) == (6021, 486)
    print("ordered binary covers on three bits: skip", n_skip, "split", n_split)


def enforcer(u, v, t, a, b, c, d):
    return [(-u, v, -t), (t, a, -b), (a, b, -c), (b, c, -d),
            (b, c, d), (t, -a, -d), (t, -a, d)]


def check_wire():
    clauses = enforcer(*range(1, 8))
    for u, v in product((0, 1), repeat=2):
        def holds(bits):
            word = (None, u, v, *bits)
            return all(any(word[abs(l)] == (l > 0) for l in clause) for clause in clauses)
        allowed = not u or v
        valid = {bits for bits in product((0, 1), repeat=5) if holds(bits)}
        assert bool(valid) == allowed
        assert ((1,)*5 in valid) == allowed
        assert all(bits[0] == 1 for bits in valid)


def matched(q, extra=0):
    """Check formulas and their projection symbolically, including unused helpers."""
    edges = cubic(q)
    n = len(edges)
    incident = [[] for _ in range(8*q*q)]
    for i, (u, v) in enumerate(edges, 1):
        incident[u].append(i)
        incident[v].append(i)

    clauses = set()
    degree = Counter()
    uses = Counter()
    # First 4n variables are copies. All other variables project to one.
    def check(clause, expected=None):
        key = frozenset(clause)
        assert len({abs(k) for k in clause}) == len(key) == 3 and key not in clauses
        clauses.add(key)
        degree.update(map(abs, key))
        projection = {((abs(k)+3)//4) * (1 if k > 0 else -1)
                      for k in key if abs(k) <= 4*n}
        if expected is None:
            assert any(x > 4*n for x in key) or any(-k in projection for k in projection)
        else:
            assert projection == expected

    def copy(lit):
        e = abs(lit)
        j = 4*(e-1) + uses[e]//2 + 1
        uses[e] += 1
        return j if lit > 0 else -j

    for v, star in enumerate(incident):
        for bits in product((0, 1), repeat=3):
            if sum(bits) % 2 != (v == 0):
                raw = [e * (1-2*b) for e, b in zip(star, bits)]
                check([copy(l) for l in raw], set(raw))
    assert uses == {e: 8 for e in range(1, n+1)} and len(clauses) == 32*q*q

    fillers = []
    for j in range(4*n):
        helper = 4*n + 5*j + 1
        v = j+2 if j % 4 != 3 else j-2
        for clause in enforcer(j+1, v, *range(helper, helper+5)):
            check(clause)
        fillers.append(helper+3)
    for j in range(0, len(fillers), 3):
        check(fillers[j:j+3])

    base = 24*n
    if extra:
        assert extra % 3 == 0 and extra >= 6
        r = extra//3
        for i, j, k in product(range(r), range(2), range(2)):
            check((base+1+i, base+1+r+(i+j) % r, base+1+2*r+(i+k) % r))
    total = base + extra
    assert degree == {v: 4 for v in range(1, total+1)}
    assert 3*len(clauses) == 4*total
    print("side", q, "variables", total, "clauses", len(clauses),
          "rounded cut bound", (4*q*q+44)//45)


if __name__ == "__main__":
    rounding()
    smallest()
    covers()
    check_wire()
    for side in (1, 2, 3, 9):
        matched(side)
    # Minimum supported length, right before the next square, and one step on.
    for length in (2598, 4611, 4614, 61494):
        side = isqrt((length-6)//288)
        assert length <= 576*side*side
        matched(side, length-288*side*side)
    # Arithmetic only at the full side-512 control length in inventory.py.
    length = 56_391_345_186_354
    side = isqrt((length-6)//288)
    assert (side, length-288*side*side) == (442_496, 164_701_746)
    assert (4*side*side+44)//45 == 17_404_685_335
