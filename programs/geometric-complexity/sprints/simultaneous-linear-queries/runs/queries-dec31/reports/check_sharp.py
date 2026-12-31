"""Exact controls for the regional estimate. Python 3, no dependencies."""

from collections import Counter
from itertools import combinations, product
from math import comb, gcd


def compressed():
    # Six inspected positions and two arbitrary outside values.
    total, width, colors = 8, 6, 3
    counts = Counter()
    for f in product(range(colors), repeat=total):
        seen, repeated = {}, []
        for i in range(width):
            if f[i] in seen:
                repeated.append(i)
            else:
                seen[f[i]] = i
        for m in range(len(repeated)+1):
            marked = set(repeated[:m])
            keep = {i: f[i] for i in range(total) if i not in marked}
            restore = {i: seen[f[i]] for i in marked}
            decoded = tuple(keep[restore[i]] if i in marked else keep[i]
                            for i in range(total))
            assert decoded == f
            counts[m] += 1
    for m in range(width+1):
        assert counts[m] <= 2**width * colors**(total-m) * width**m
    assert counts[5] == colors**3 and counts[6] == 0
    # A directed cycle of pointers with no retained value is ambiguous.
    constraints = [(i, 1-i) for i in range(2)]
    compatible = [f for f in product(range(colors), repeat=2)
                  if all(f[i] == f[j] for i, j in constraints)]
    assert len(compatible) == colors > 1
    print("slot assignments", colors**total, "encodings", sum(counts.values()))


def arithmetic():
    # Check only the integer bases, exponents and floor jumps. No u^u object.
    cases = 0
    for q in range(2, 66):
        a = 2**8 * (18*q)**5
        threshold = a**(2*q) + 1
        first_multiple = ((threshold+q-1)//q + 1)*q
        for u in (threshold, first_multiple-1, first_multiple, first_multiple+1):
            l = u//q
            h, s, w = 3*q*u, 5*u+2*l, 4*u+l
            assert 3*q <= u and a**(2*q) < u <= 2*q*l
            assert s == u+l+w and h*s <= 18*q*u*u
            assert 2*l <= u and w <= 5*u and s <= 6*u
            assert u*u+l*u <= l*h and h <= u*u
            assert l+4*u+2*w == 3*w
            # With only five slots per row and this expansion surplus,
            # even the powers of u alone lose the counting comparison.
            w0 = 5*u-(u+l)
            assert h*5*u >= u*u and 4*u+2*w0 > 3*w0
            cases += 1
    print("integer threshold and rounding checks", cases)


def rank(rows):
    pivots = {}
    for raw in rows:
        row = list(raw)
        for j in range(len(row)):
            v = row[j]
            if not v:
                continue
            if j not in pivots:
                pivots[j] = row
                break
            p = pivots[j]
            row = [p[j]*x - v*y for x, y in zip(row, p)]
    return len(pivots)


def outer(a, y):
    return tuple(x*t for x in a for t in y)


def path_test():
    # Label 2i is the first column direction of the list for x_i.
    x = [(1, i) for i in range(4)]
    pairs = [frozenset([2*i, 2*i+1]) for i in range(4)]
    path = [0, 2, 4, 6, 1]
    auxiliaries = [5, 7, 3, 3]
    triples = [frozenset([i, j, t]) for i, j, t in zip(path, path[1:], auxiliaries)]
    special = [(2, 4), (2, 6), (2, 2), (3, 3)]
    lists = {a: pairs[0] | pairs[1] for a in product(range(16), repeat=2)}
    lists[(0, 0)] = frozenset()
    lists.update(zip(x, pairs))
    lists.update(zip(special, triples))
    assert len(lists) == 16**2 and max(map(len, lists.values())) == 4
    # At cost three each list can be padded to a triple. No two
    # independent requests can use that same triple in its own region.
    directions = {(i//gcd(i, j), j//gcd(i, j)) for i, j in lists if i or j}
    assert len(directions) == 145 and len(directions) > comb(8, 3)
    assert all(rank([outer(a, y) for a in pair for y in ((1, 0), (0, 1))]) == 4
               for pair in combinations(directions, 2))
    print("grid directions", len(directions), "padded triples", comb(8, 3))
    for t, a in enumerate(special):
        assert rank([a, x[auxiliaries[t]//2]]) == 1
        i, j = path[t:t+2]
        assert len({i//2, j//2, auxiliaries[t]//2}) == 3
        assert rank([x[i//2], x[j//2]]) == 2
    # Every way of breaking the path works. Verify both coordinate
    # outputs on every request, by exact span containment.
    choices = []
    for cut in range(4):
        y = [(1, 1)]*8
        for k, i in enumerate(path):
            y[i] = (1, 0) if k <= cut else (0, 1)
        d = [outer(x[i//2], y[i]) for i in range(8)]
        assert rank(d) == 4
        covered = set()
        for a, indices in lists.items():
            chosen = [d[i] for i in indices]
            if rank(chosen) == rank(chosen+[outer(a, (1, 0)), outer(a, (0, 1))]):
                covered.add(a)
        assert set(lists)-covered == {special[cut]}
        choices.append(covered)
    # Equality of output lines follows on each edge by projecting
    # modulo its auxiliary input line. Check transitive closure.
    connected = {0}
    for i, j in zip(path, path[1:]):
        assert i in connected
        connected.add(j)
    assert 1 in connected and pairs[0] <= connected
    counts = Counter()
    conflicts = []
    checks = 0
    for w in range(9):
        for sample in combinations(range(8), w):
            required = {a for a, s in lists.items() if len(s-set(sample)) < 2}
            feasible = [cut for cut, valid in enumerate(choices) if required <= valid]
            if w <= 4:
                assert feasible
                checks += len(lists)
                counts["regions"] += 1
            if all(len(t-set(sample)) < 2 for t in triples):
                assert w >= 5
                counts["all edges at five"] += int(w == 5)
            if all(a in required for a in x+special):
                assert not feasible
                counts["forced conflicts at five"] += int(w == 5)
                if w == 5:
                    conflicts.append(sample)
    assert counts["regions"] == 163 and counts["forced conflicts at five"] == 3
    print("first failing region", conflicts[0])
    print("grid requests", len(lists), "regions", counts["regions"], "cases", checks)
    print("five-label samples hitting all triples", counts["all edges at five"],
          "also hitting every pair", counts["forced conflicts at five"])


if __name__ == "__main__":
    compressed()
    arithmetic()
    path_test()
