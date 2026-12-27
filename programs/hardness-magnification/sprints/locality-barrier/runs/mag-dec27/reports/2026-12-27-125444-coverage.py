"""Finite incidence and centering controls for arbitrary-address programs."""
from itertools import combinations_with_replacement, product
from math import prod


def coverage():
    # Three points, two slots, six programs. Distinct labels can touch
    # exactly the same positions. Include repeated programs within an input.
    points, slots, width, threshold = 3, 2, 2, 2
    names = range(6)
    touched = [{i % 3, (i + 1) % 3} for i in names]
    catalog = tuple(combinations_with_replacement(names, slots))
    seen = trials = full = tight = 0
    for rows in product(catalog, repeat=points):
        users = [{x for x, row in enumerate(rows) if p in row} for p in names]
        popular = {p for p in names if len(users[p]) >= threshold}
        seen += 1
        # At most one exceptional point per program, restricted to its users.
        for exception in product(*[[-1] + sorted(X) for X in users]):
            trials += 1
            ord_load = sum(exception[p] != -1 for p in popular)
            assert threshold * ord_load <= points * slots
            bad = [{p for p in set(row) if exception[p] == x}
                   for x, row in enumerate(rows)]
            need = min(len(set().union(*(touched[p] for p in S))) for S in bad)
            if need == 0:
                continue
            rare_cover = sum(len(set().union(*(touched[p] for p in set(row) - popular)))
                             for row in rows)
            lhs = threshold * points * need
            rhs = threshold * rare_cover + width * points * slots
            assert lhs <= rhs
            full += need == 3
            tight += lhs == rhs
    assert full and tight
    print("schedules, exception patterns, full covers, tight positive bounds",
          seen, trials, full, tight)

    # Slot-by-slot multiplicities can understate how many points know a name.
    rotate = [[(s+x) % 4 for s in range(4)] for x in range(4)]
    assert all(len(set(col)) == 4 for col in zip(*rotate))
    assert all(set(row) == set(range(4)) for row in rotate)
    # Counting a repeated failing program multiple times is invalid.
    repeats = ((0, 0, 1), (1, 1, 0))
    distinct = sum(x in row for x, row in enumerate(repeats))
    wrong = sum(row.count(x) for x, row in enumerate(repeats))
    assert 2*distinct <= 2*3 < 2*wrong


def walsh(values):
    a = list(values)
    step = 1
    while step < len(a):
        for base in range(0, len(a), 2 * step):
            for j in range(base, base + step):
                x, y = a[j], a[j + step]
                a[j], a[j + step] = x + y, x - y
        step *= 2
    return a


def singleton():
    # Bits 0,1,2 private, bit 3 shared. For each function and each shared
    # value choose either sign or zero as coefficient of its private sign.
    checked = 0
    for a in product((-1, 0, 1), repeat=6):
        vals = [[a[2*i+(x >> 3)] * (-1)**((x >> i) & 1) for x in range(16)]
                for i in range(3)]
        for word in combinations_with_replacement(range(3), 4):
            mask = sum(1 << i for i in range(3) if word.count(i) == 1)
            coeff = walsh(prod(vals[i][x] for i in word) for x in range(16))
            assert all((z & mask) == mask for z, c in enumerate(coeff) if c)
            checked += 1
    shared = [(-1)**(x >> 3) for x in range(16)]
    assert sum(shared) == 0 and walsh(v*v for v in shared)[0] == 16
    print("centered singleton Fourier checks", checked)


def partitions():
    # Two states, three occurrences, two raw bits. Test full transformation
    # equality and Boolean coarsenings. Canonicalize the names of cells.
    maps = tuple(product(range(2), repeat=2))
    options = tuple(product(range(2), maps, maps))

    def compose(a, b):
        return b[a[0]], b[a[1]]

    def eval_word(program, x):
        y = (0, 1)
        for i, z, o in program:
            y = compose(y, o if x >> i & 1 else z)
        return y

    def cells(outputs):
        return tuple(outputs.index(value) for value in outputs)

    seen = {}
    tested = reduced = 0
    for word in product(options, repeat=3):
        v = [eval_word(word, x) for x in range(4)]
        labels = [maps.index(y) for y in v]
        for decoder in (tuple(range(4)), (0, 0, 1, 1), (0, 1, 1, 0)):
            pi = cells([decoder[z] for z in labels])
            core = {i for i in range(2) if any(pi[x] != pi[x ^ (1 << i)] for x in range(4))}
            out = []
            start = (0, 1)
            for i, z, o in word:
                if i in core:
                    out.append((i, compose(start, z), compose(start, o)))
                    start = (0, 1)
                else:
                    start = compose(start, z)
            if out:
                i, z, o = out[-1]
                out[-1] = (i, compose(z, start), compose(o, start))
            assert {i for i, _, _ in out} == core
            refined = [eval_word(out, x) for x in range(4)]
            # There must be a well-defined map to the requested cells.
            assert all(refined[x] != refined[y] or pi[x] == pi[y]
                       for x in range(4) for y in range(4))
            assert seen.setdefault(pi, core) == core
            tested += 1
            reduced += len(out) < len(word)
    print("partition tests, pruned, distinct partitions", tested, reduced, len(seen))


def pencil():
    # Diagonal pencil diag(x,y,x+y) over the binary field.
    assert max(x+y+(x ^ y) for x, y in product(range(2), repeat=2)) == 2
    assert all((x*y*(x ^ y)) == 0 for x, y in product(range(2), repeat=2))
    # In a larger field 1, a, 1+a are nonzero for a outside {0,1}.
    assert len({0, 1, 2, 1 ^ 2}) == 4


if __name__ == "__main__":
    coverage()
    singleton()
    pencil()
    partitions()
