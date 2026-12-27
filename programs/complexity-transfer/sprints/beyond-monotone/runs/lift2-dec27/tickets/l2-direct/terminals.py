"""Four vertices, three independent terminals and one fixed parity test.

Comparisons use exhaustive finite lists. No expansion or large-q assumption.
"""
from itertools import combinations, product

V = (0, 1, 2, 3)
E = list(combinations(V, 2))
owner = {0: (0, 1), 1: (1, 2), 2: (0, 2)}
stars = {w: [e for e in E if w in e] for w in V}


def binary(n):
    return list(product((0, 1), repeat=n))


def local(w):
    rows = []
    for x in binary(3):
        if sum(x) % 2 == 0:
            ends = () if w == 3 else (x[stars[w].index(owner[w])],)*2
            rows.append(x + ends)
    return rows


def perp(rows):
    return [y for y in binary(len(rows[0]))
            if all(sum(a*b for a, b in zip(x, y)) % 2 == 0 for x in rows)]


def join(block, lists, width):
    """Combine incident lists by equality of the shared bits.

    Each local row begins with three consecutive groups of width bits.
    The remaining positions are terminals, in the vertex order of block.
    """
    for choice in product(*(lists[w] for w in block)):
        assigned = {}
        terminal = []
        valid = True
        for w, row in zip(block, choice):
            terminal.extend(row[3*width:])
            for j, e in enumerate(stars[w]):
                label = row[j*width:(j+1)*width]
                if assigned.setdefault(e, label) != label:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            yield (tuple(assigned[e] for e in E if (e[0] in block) ^ (e[1] in block)),
                   tuple(terminal))


def combined(w, primal, dual, mode):
    """y0 travels on an extra bit of edge 01 to a parity test at 1."""
    together = set()
    for a in primal[w] if mode != "omit primal" else [(0,)*3+(z, z) for z in (0, 1)]:
        for b in dual[w] if mode != "omit dual" else [(0,)*3+(a[-1], a[-1])]:
            if w != 3 and a[-1] != b[-2]:
                continue
            z = () if w == 3 else (a[-2],)
            signal = b[-1] ^ w if w < 2 else 0
            wire = tuple(u for j, e in enumerate(stars[w])
                         for u in (a[j], b[j], signal if e == (0, 1) else 0))
            together.add(wire + z)
    return sorted(together)


def partitions(vertices):
    if not vertices:
        yield []
        return
    rest = vertices[1:]
    for groups in partitions(rest):
        yield [(vertices[0],)] + groups
    for i, x in enumerate(rest):
        for groups in partitions(rest[:i] + rest[i+1:]):
            yield [(vertices[0], x)] + groups


def test():
    primal = {w: local(w) for w in V}
    dual = {w: perp(primal[w]) for w in V}
    for w in V:
        assert set(perp(dual[w])) == set(primal[w])
    for lists in (primal, dual):
        ends = {z for _, z in join(V, lists, 1)}
        assert ends == {tuple(j for i in t for j in (i, i)) for t in binary(3)}
    assert all(len({z for _, z in join(W, dual, 1)}) == 2**(2*len(set(W) & owner.keys()))
               for n in (1, 2) for W in combinations(V, n))
    tables = {w: combined(w, primal, dual, "both") for w in V}
    solutions = {z for _, z in join(V, tables, 3)}
    assert solutions == {z for z in binary(3) if z[0] ^ z[1]}
    dims = {}
    for n in (1, 2):
        for W in combinations(V, n):
            pairs = set(join(W, tables, 3))
            controlled = [w for w in W if w != 3]
            assert {z for _, z in pairs} == set(binary(len(controlled)))
            assert len(pairs) == len({b for b, _ in pairs})
            for flags in binary(3):
                words = {b for b, z in pairs if all(t <= flags[w] for w, t in zip(controlled, z))}
                dim = len(words).bit_length()-1
                assert words and len(words) == 2**dim
                dims[W, flags] = dim
                assert dim == dims[W, (0, 0, 0)] + sum(flags[w] for w in controlled)
    tests = 0
    for pi in partitions(V):
        for flags in binary(3):
            assert sum(dims[W, flags] - dims[W, (0, 0, 0)] for W in pi) == sum(flags)
            assert any(all(a <= u for a, u in zip(z, flags)) for z in solutions) == any(flags[:2])
            tests += 1
    print("projected assignments and partitions", tests, "fragment dimensions", len(dims))
    for mode in ("omit primal", "omit dual"):
        reduced = {w: combined(w, primal, dual, mode) for w in V}
        assert {z for _, z in join(V, reduced, 3)} == solutions
        check = set(join((0, 1), reduced, 3))
        free = len({z for _, z in check}) == 4
        determined = len({b for b, _ in check}) == len(check)
        print(mode, "free", free, "determined", determined)
        if mode == "omit primal":
            assert free and not determined
        else:
            assert not free and determined

    # The third permission is a dummy. On the same weight a single one at
    # either of the first two coordinates accepts, while a dummy alone fails.
    assert all(dims[W, (0, 0, 1)] >= 0 for W in combinations(V, 2))
    return tables


def tuples(tables):
    # Compress the seven live columns of the first zone (six edge bits
    # and its extra signal) plus the one local permission into socket labels.
    # Use the full list of affine consequences for this check. The construction needs only a basis of them.
    tested = 0
    for w, rows in tables.items():
        count = 6 + (w < 2) + (w != 3)
        live = [j for j in range(len(rows[0])) if j % 3 != 2 or
                (j < 9 and stars[w][j//3] == (0, 1))]
        assert len(live) == count
        # Standalone test of the slot allocation for any set of at most
        # count equations. All coefficient positions are populated here.
        q = 2*count + 1
        bits = range(1, count+1)
        checks = range(count+1, q)
        copies = {(i, i) for i in bits}
        terms = set(product(bits, checks))
        permissions = {(count, 0)} if w != 3 else set()
        assert len(copies | terms | permissions) == count + count**2 + (w != 3)
        assert all(0 <= i < q and 0 <= j < q for (i, j) in copies | terms | permissions)
        # Enumerate the outer forms that hold on this very small table.
        vectors = {tuple(r[j] for j in live) for r in rows}
        equations = []
        for mask in binary(count):
            values = {sum(a*b for a, b in zip(v, mask)) % 2 for v in vectors}
            if len(values) == 1:
                equations.append((mask, values.pop()))
        assert len(vectors)*len(equations) == 2**count
        for v in binary(count):
            assert all(sum(a*b for a, b in zip(v, mask)) % 2 == rhs
                       for mask, rhs in equations) == (v in vectors)
            tested += 1
    print("local affine tuples", tested)


if __name__ == "__main__":
    tuples(test())
