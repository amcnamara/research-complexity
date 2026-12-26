"""Exact integer checks for the ordering mass review. No external packages."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, prod


def choose(x, k):
    return comb(x, k) if x >= 0 else (-1)**k * comb(k-1-x, k)


@cache
def project(b, offset):
    """Interpolation on 0,...,b-1 by the Newton forward difference formula."""
    out = tuple(sum(choose(offset, j)*(-1)**(j-i)*comb(j, i)
                    for j in range(i, b)) for i in range(b))
    for e in range(b):
        assert sum(w*comb(i, e) for i, w in enumerate(out)) == choose(offset, e)
    return tuple((i, w) for i, w in enumerate(out) if w)


def gaps(m, u):
    return zip((0,) + tuple(i+1 for i in u), u + (m,), strict=True)


def build_level(m, b, t, old):
    """Sweep all lines in a coordinate at once. First coordinate uses [b,2b)."""
    state = {}
    for i in range(t):
        for u in combinations(range(b, m), t-1):
            a = 0 if not i else u[i-1]+1
            h = m if i == t-1 else u[i]
            first = b if i == 0 else h-b
            target = old.get(u, 0)
            adjustment = Counter()
            for y in range(a, h):
                diff = target - state.get(u[:i] + (y,) + u[i:], 0)
                if diff:
                    for j, value in project(b, y-first):
                        x = first+j
                        assert max(b, a) <= x < h
                        adjustment[x] += diff*value
            for x, delta in adjustment.items():
                key = u[:i] + (x,) + u[i:]
                state[key] = state.get(key, 0) + delta
        # Test that this entire sweep preserved all previously filled margins.
        if m <= 16:
            check_lines(m, b, t, old, state, i+1)
    return {u: v for u, v in state.items() if v}


def check_lines(m, b, t, old, state, filled):
    """All retained tuples in the full interval, including excluded ranks."""
    assert all(len(u) == t and tuple(sorted(set(u))) == u and b <= u[0] and u[-1] < m
               for u in state)
    checked = 0
    for u in combinations(range(m), t-1):
        scale = old.get(u, 0)
        for i, (a, h) in enumerate(gaps(m, u)):
            if i >= filled:
                break
            values = [(y, state.get(u[:i]+(y,)+u[i:], 0)) for y in range(a, h)]
            for e in range(b):
                lhs = sum(v * comb(y, e) for y, v in values if v)
                rhs = scale * (comb(h, e+1) - comb(a, e+1))
                assert lhs == rhs, (m, t, i, u, e, lhs, rhs)
                checked += 1
    return checked


def build(d, stop):
    m = 2**d
    tables = [{(): 1}]
    count = 0
    for t in range(1, stop+1):
        b = m >> t
        state = build_level(m, b, t, tables[-1])
        count += check_lines(m, b, t, tables[-1], state, t)
        assert max(map(abs, state.values())) <= (2*m)**(2*m)
        assert sum(state.values()) == comb(m, t)
        tables.append(state)
    # One degree past the first level cannot be demanded from any such weights.
    g = lambda x: prod(x-j for j in range(m//2, m))
    assert sum(map(g, range(m))) != 0 and not any(g(x) for (x,) in tables[1])
    print("ranks", m, "last level", stop, "line equations", count,
          "nonzeros", [len(t) for t in tables])
    return tables


def count_slots(m, pos, ranks, length):
    """Ways to complete a sorted tuple with fixed values at specified positions."""
    return prod(comb(h-a, j-i) for (a, h), (i, j) in
                zip(gaps(m, ranks), gaps(length, pos), strict=True))


def census(m, tables, s):
    """Compare the laws under each cover directly against their intersection.
    Fix the order on the union and all common ranks. Complete the unmarked
    slots by counting subsets, without a deletion chain or moment formulas.
    """
    patterns = tests = 0
    for a, other in product(range(s+1), repeat=2):
        for c in range(min(a, other)+1):
            length = a+other-c
            for pos in combinations(range(length), a):
                counts = [(ranks, value*count_slots(m, pos, ranks, length))
                          for ranks, value in tables[a].items()]
                for inside in combinations(range(a), c):
                    common = tuple(pos[i] for i in inside)
                    found = Counter()
                    for ranks, value in counts:
                        found[tuple(ranks[i] for i in inside)] += value
                    for r in combinations(range(m), c):
                        want = tables[c].get(r, 0)*count_slots(m, common, r, length)
                        assert found[r] == want, (m, pos, common, r, found[r], want)
                        tests += 1
                    patterns += 1
    print("covered observations", m, "s", s, "patterns", patterns, "tests", tests)


def boundary(tables):
    # Four labels and two disjoint covers of size two. The event that both
    # vertices in A beat both in B depends only on their common comparisons.
    w = tables[2]
    assert w.get((0, 1), 0) == 0 and w[(2, 3)] == 6
    print("insufficient moments, cross event numerators out of 6", 0, 6)


def all_columns(n):
    """Every partial orientation as a bit set of full tournaments."""
    pairs = list(combinations(range(n), 2))
    size = 1 << len(pairs)
    universe = (1 << size) - 1
    arrows = {}
    for j, (x, y) in enumerate(pairs):
        arrows[x, y] = sum(1 << k for k in range(size) if (k >> j) & 1)
        arrows[y, x] = arrows[x, y] ^ universe
    stars = []
    for v in range(n):
        w = universe
        for u in range(n):
            if v != u:
                w &= arrows[v, u]
        stars.append(w)
    assert all(a & b == 0 for a, b in combinations(stars, 2))
    free = universe ^ sum(stars)
    top = 0
    cycles = []
    for x, y, z in combinations(range(n), 3):
        above = universe
        for u in (x, y, z):
            for v in set(range(n)) - {x, y, z}:
                above &= arrows[u, v]
        for a, b in ((y, z), (z, y)):
            tri = arrows[x, a] & arrows[a, b] & arrows[b, x]
            cycles.append(tri)
            assert top & tri & above == 0
            top |= tri & above
    assert top & ~free == 0 and (top == free) == (n == 3)

    total = triangles = max_loss = 0
    for choices in product(*((universe, arrows[e], universe ^ arrows[e]) for e in pairs)):
        w = universe
        for column in choices:
            w &= column
        assert w
        tri = any((w & t) == w for t in cycles)
        if tri or any((w & s) == w for s in stars):
            total += 1
        if tri:
            triangles += 1
            removed = [w & star for star in stars if w & star]
            assert w - sum(removed) == w & free
            max_loss = max(max_loss, len(removed))
    assert max_loss == n-3
    print("columns", n, "permitted", total, "triangle", triangles,
          "possible star terms", max_loss, "missed by top triangles", (free ^ top).bit_count())

    if n == 5:
        # Perturb any putative extension by the product of signs on a triangle
        # and the star at 3. Its sum on any cylinder covered by two rows is zero.
        support = {(0, 1), (0, 2), (1, 2)} | {e for e in pairs if 3 in e}
        assert all(any(i not in c and j not in c for i, j in support)
                   for c in combinations(range(n), 2))
        mask = sum(1 << pairs.index(e) for e in support)
        def signed(event):
            return sum((-1)**((x & mask).bit_count()) for x in range(size) if (event >> x) & 1)
        assert signed(cycles[0]) == 0 and abs(signed(cycles[0] & free)) == 8
        print("sign perturbation on oriented triangle before/after removing winners",
              signed(cycles[0]), signed(cycles[0] & free))


def placement(n, m, a):
    """Count blocks by full, single and missed edges in a fixed matching.
    The contribution with enough hits is discounted by exactly the tail pairs.
    """
    trials = 0
    for q in range(n//2+1):
        total = weighted = envelope = 0
        for both in range(min(m//2, q)+1):
            for single in range(min(m-2*both, q-both)+1):
                h = 2*both + single
                count = (comb(q, both) * comb(q-both, single) * (1 << single)
                         * comb(n-2*q, m-h))
                total += count
                if h >= a:
                    # Multiply through by 2^q.
                    weighted += count << (both+single)
                    envelope += count << h
                trials += 1
        assert total == comb(n, m)
        assert weighted <= envelope
        assert envelope * n**a * 32**q <= (total << q) * (8*m)**a * 25**q
    print("matching", n, m, "threshold", a, "sizes", n//2+1, "classes", trials)


def compare_pinned(ours):
    """Replay the pinned code, with the census here as a separate check."""
    from hashlib import sha256
    from pathlib import Path
    from runpy import run_path
    from subprocess import check_output
    from tempfile import TemporaryDirectory

    path = "programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-growth/ranks.py"
    pin = "121e1d8c9e3aa4d51ec03bffa0349758e22ef145"
    data = check_output(["git", "show", f"{pin}:{path}"])
    if sha256(data).hexdigest() != "05937b8df18d58e231360042de9733afd2b6e1daa7847d3d670c2e1246cb25fa":
        raise ValueError("pinned file mismatch")
    with TemporaryDirectory() as tmp:
        script = Path(tmp) / "ranks.py"
        script.write_bytes(data)
        parent = run_path(str(script))
    alternate = parent["build"](5)
    assert len(alternate[-1]) != len(ours[-1])
    print("pinned depths", [len(t) for t in alternate])
    census(32, alternate, 2)
    partial = [{(): 1}]
    for t in range(1, 4):
        b = 64 >> t
        level = parent["complete"](partial[-1], 64, t, b)
        check_lines(64, b, t, partial[-1], level, t)
        partial.append(level)
    census(64, partial, 3)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    for depth in range(1, 6):
        weights = build(depth, depth)
        if depth == 2:
            boundary(weights)
    census(32, weights, 2)
    census(64, build(6, 3), 3)
    for n in range(3, 6):
        all_columns(n)
    placement(96, 8, 3)
    placement(384, 32, 3)
    placement(768, 64, 4)
    compare_pinned(weights)
