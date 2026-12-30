"""Exact controls for check-cut-sum. Standard library only."""

from fractions import Fraction
from itertools import combinations, product


def rank(rows):
    basis = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i in range(len(v)):
            x = v[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = [y / x for y in v]
                break
            v = [y - x*z for y, z in zip(v, basis[i], strict=True)]
    return len(basis)


def unit(n, i):
    return tuple(int(i == j) for j in range(n))


def combine(*terms):
    return tuple(sum(c*x for (c, _), x in zip(terms, col, strict=True))
                 for col in zip(*(row for _, row in terms), strict=True))


def diff(a, b):
    return combine((1, a), (-1, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def summation(rows):
    return combine(*((1, v) for v in rows))


def simplexes():
    # Readout of coordinate scores, with no hidden affine wiring.
    for g in (3, 7, 15):
        for balanced in (False, True):
            nodes = [tuple([0]*g) for _ in range(g+1)]
            rows = []
            for i in range(g):
                a = nodes.pop(0)
                b = nodes.pop(0)
                rows.append(diff(a, b))
                # Use the second term as the base throughout.
                nodes.insert(len(nodes) if balanced else 0, summation([b, unit(g, i)]))
            s = sum(rank([r[:k] for r in rows[k:]]) for k in range(g))
            assert s == (g-1 if not balanced else (g*g-1)//4)
            print("simplex", "balanced" if balanced else "running", g, s)


def odd_test():
    def odd(p):
        return max(p) + min(p)
    for m in (2, 3, 4):
        count = 0
        for v in product(range(-2, 3), repeat=m):
            delta = set()
            for i in range(m):
                for j in range(m):
                    if i == j:
                        continue
                    z = tuple(5*((a == i)-(a == j)) for a in range(m))
                    change = odd(summation([z, v])) - odd(z)
                    assert change == v[i]+v[j]
                    delta.add(change)
            assert (len(delta) == 1) == (m == 2 or len(set(v)) == 1)
            count += len(delta) == 1
        print("constant odd increments", m, count)


def face():
    # Independent small packing instance with two banks of four data bits.
    left = [(1, 1, 1, 0), (1, 0, 1, 1)]
    right = [(0, 1, 1, 1), (1, 1, 1, 0)]
    pairs = list(combinations(range(12), 2))
    cross = [12+pairs.index((i, j)) for i in range(4, 8) for j in range(8, 12)]

    def lift(x):
        return (*x, *(x[i]*x[j] for i, j in pairs))

    def score(x):
        loss = (x[0]+x[1]-1)**2 + (x[2]+x[3]-1)**2
        for offset, data in [(0, left), (2, right)]:
            for a in range(4):
                u = sum(x[offset+j]*data[j][a] for j in range(2))
                loss += (x[4+2*offset+a]-u)**2
        return 2-loss

    singles = [score(unit(12, i)) for i in range(12)]
    w = (*singles, *(score(summation([unit(12, i), unit(12, j)]))
                     - singles[i] - singles[j] for i, j in pairs))
    winners = []
    for x in product(range(2), repeat=12):
        assert dot(w, lift(x)) == score(x) <= 2
        if score(x) == 2:
            winners.append(lift(x))
    y = [lift(unit(2, i)+unit(2, j)+left[i]+right[j])
         for i, j in product(range(2), repeat=2)]
    assert set(winners) == set(y)
    def project(row):
        return tuple(row[i] for i in cross)
    prods = list(map(project, y))
    assert rank(prods) == 4 and rank([diff(row, prods[0]) for row in prods]) == 3
    for a in range(4):
        for positions in ([4*a+j for j in range(4)], [4*j+a for j in range(4)]):
            assert rank(prods+[unit(16, j) for j in positions]) == 8
    print("penalty", 2**12, len(winners), "independent products", rank(prods))
    return w, y, cross


def exact_circuit(w, y, cross, order, flips):
    # All vertices below are scalar. Raw terms may enter any affine gate.
    n = len(w)
    zero = (0,)*n
    vertices = {}
    def linear(key, raw, *sources):
        vertices[key] = (raw, dict(sources))

    def maximum(key, left, right):
        vertices[key] = (right, left) if key in flips else (left, right)

    linear("zero", zero)
    for i in range(4):
        z = unit(n, cross[i])
        t = summation([y[i], z])
        linear(f"t{i}", t)
        linear(f"m{i}", diff(zero, t))
        maximum(f"p{i}", f"t{i}", "zero")
        maximum(f"n{i}", f"m{i}", "zero")
        linear(f"l{i}", diff(zero, z), (f"p{i}", 1), (f"n{i}", -1))
    linear("q", zero, *((f"l{i}", (-2)**i) for i in range(4)))
    for i in range(4):
        linear(f"f{i}", zero, (f"l{i}", 1), ("q", 1))
    for i in order:
        maximum(f"a{i}", f"f{2*i}", f"f{2*i+1}")
    maximum("top", "a0", "a1")
    linear("mask", diff(y[0], y[1]))
    maximum("extra1", "mask", "zero")
    maximum("extra2", "mask", "zero")
    linear("out", zero, ("top", 1), ("q", -1), ("extra1", 1), ("extra2", -1))
    names = [k for k, (u, _) in vertices.items() if isinstance(u, str)]
    g = len(names)

    # q is shared by all four score leaves. The constant zero may be
    # removed from all bags without invalidating the decomposition.
    root = {"zero", "q", "top", "a0", "a1", "out"}
    branches = []
    for i in range(4):
        root.update({f"l{i}", f"f{i}"})
        branches.append({"q", "zero"} | {f"{s}{i}" for s in "tmpnlf"})
    branches.append({"mask", "extra1", "extra2", "out", "zero"})
    bags = [root]+branches
    assert set.union(*bags) == set(vertices)
    for a, b in combinations(branches, 2):
        assert a & b <= root
    for node, (u, v) in vertices.items():
        for predecessor in ((u, v) if isinstance(u, str) else v):
            assert any({node, predecessor} <= bag for bag in bags)

    def collect(stop, formal):
        # Formal rows include a coordinate for each gate. Otherwise substitute
        # all strict signs and set the bit of every tied gate to zero.
        val, gap = {}, {}
        for node, (u, v) in vertices.items():
            if node in stop:
                val[node] = zero+(0,)*g
            elif isinstance(u, str):
                gap[node] = diff(val[u], val[v])
                if formal:
                    val[node] = summation([val[v], unit(n+g, n+names.index(node))])
                else:
                    val[node] = val[u] if dot(gap[node][:n], w) > 0 else val[v]
            else:
                val[node] = combine((1, u+(0,)*g), *((c, val[j]) for j, c in v.items()))
        return val, gap

    def pr(row):
        return tuple(row[i] for i in cross)
    val, forms = collect(set(), True)
    signals, gaps = collect(set(), False)
    matrix = [forms[key][n:] for key in names]
    assert all(not any(row[i:]) for i, row in enumerate(matrix))
    cuts = tuple(rank([r[:k] for r in matrix[k:]]) for k in range(g))
    active = {names[i] for i in range(g)
              if any(matrix[i]) or any(row[i] for row in matrix)}
    assert set(names)-active == {"extra1", "extra2"}
    tied = {i for i in active if dot(gaps[i][:n], w) == 0}
    assert tied == {"top", "a0", "a1"}
    basis = [pr(diff(v, y[0])) for v in y[1:]]
    assert rank([pr(gaps[i]) for i in tied]) == rank(basis+[pr(gaps[i]) for i in tied]) == 3

    # Test the shifted partition including partial blocks at BOTH ends.
    for h in range(1, g+3):
        parts = []
        for residue in range(h):
            starts = [0]+[k for k in range(1, g) if k % h == residue]
            assert max(j-i for i, j in zip(starts, starts[1:]+[g])) <= h
            parts.append(sum(cuts[i] for i in starts))
        assert sum(parts) == sum(cuts)
        assert min(parts)*h <= sum(cuts)
    for a in range(0, g, 4):
        block = set(names[a:a+4]) & active
        raw = [pr(forms[i]) for i in block]
        # The cancelling pair straddles the last two blocks.
        if not block:
            continue
        all_raw = [pr(forms[i]) for i in names[a:a+4]]
        # The ordered proof can exclude isolated rows.
        avoids = rank(basis+raw) == 3+rank(raw)
        # Flipping just one slot in each of two different score paths
        # can expose a raw winner difference in the comparator block.
        assert avoids == (a != 8 or not {"p0", "n3"} <= flips), (a, order, flips, avoids)
        assert rank([pr(gaps[i]) for i in block & tied]) <= cuts[a]
        if "extra1" in names[a:a+4]:
            assert rank(basis+all_raw) < 3+rank(all_raw)

    # Move one tied comparator onto a bag intersection in the second test.
    for extended in (False, True):
        if extended:
            branches[0].add("a0")
        separator = set.union(*(bag & root for bag in branches))
        _, local = collect(separator, True)
        cost = sum(len(root & leaf) for leaf in branches)
        assert sum(len(bag & separator) for bag in bags) <= 2*cost
        total = len(separator & tied)
        for bag in bags:
            inner = (bag-separator) & set(names)
            if not inner & tied:
                continue
            raw = [pr(local[k]) for k in inner]
            incoming = [pr(signals[k]) for k in bag & separator]
            slopes = [pr(gaps[k]) for k in inner & tied]
            assert rank(basis+raw) == rank(raw)+3
            assert rank(raw+incoming+slopes) == rank(raw+incoming)
            assert rank(slopes) <= rank(incoming) <= len(bag & separator)
            total += rank(slopes)
        assert total == 3 <= 3*cost

    # Check the readout at a perturbation for each winning word.
    for i in range(4):
        x = combine((10, w), (1, unit(n, 12+list(combinations(range(12), 2))
                                      .index((i//2, 2+i%2)))))
        h = [0]*g
        for j, key in enumerate(names):
            h[j] = max(0, dot(forms[key], x+tuple(h)))
        assert dot(val["out"], x+tuple(h)) == max(dot(v, x) for v in y) == 21
    return cuts


if __name__ == "__main__":
    simplexes()
    odd_test()
    center, scores, coords = face()
    runs = failures = 0
    for sequence in ((0, 1), (1, 0)):
        reference = exact_circuit(center, scores, coords, sequence, set())
        for mask in product(range(2), repeat=5):
            swap = {k for k, bit in zip(("a0", "a1", "top", "p0", "n3"), mask) if bit}
            assert exact_circuit(center, scores, coords, sequence, swap) == reference
            runs += 1
            failures += {"p0", "n3"} <= swap
    print("layout and slot tests", runs, "cut ranks", reference)
    print("fixed face fails raw avoidance", failures)
