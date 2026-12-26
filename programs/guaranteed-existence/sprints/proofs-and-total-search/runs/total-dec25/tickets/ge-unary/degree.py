"""Exact checks for degree.md. Python 3.12+, no third-party dependencies."""
from collections import Counter
from fractions import Fraction
from itertools import product


def rows(t):
    return [row for i in range(t) for row in (
        (f"a{i}", f"c{i}"), (f"b{i}", f"c{i}"),
        (f"a{i}", f"b{i}", f"a{i+1}"))]


def weights(t, initial):
    z = {"a0": initial}
    for i in range(t):
        u = z[f"a{i}"]
        z.update({f"b{i}": u, f"c{i}": 1-u, f"a{i+1}": 1-2*u})
    return z


def blocks(R, j):
    # Singleton ones and maximal intervals of zeros, with cuts numbered 0..m.
    left = 0
    for i, row in enumerate(R):
        if j in row:
            if left < i:
                yield left, i, 0
            yield i, i+1, 1
            left = i+1
    if left < len(R):
        yield left, len(R), 0


def clauses(R):
    """A literal (name, bit) is true when name equals bit. Return violations."""
    result = {}
    m = len(R)

    def add(j, sign, block, cube):
        num = 3 - len(cube)
        flags = [f"p{len(result)}.{k}" for k in range(num)]
        for bits in product((0, 1), repeat=num):
            key = frozenset(cube + list(zip(flags, bits)))
            assert len(dict(key)) == 3 and key not in result
            result[key] = (j, sign, block)

    for j in sorted(set().union(*R)):
        add(j, 1, None, [(j, 1)])
        for l, r, e in blocks(R, j):
            for forward in (1, 0):
                cube = [(j, 1-e)]
                if l:
                    cube.append((f"y{l}", forward))
                if r != m:
                    cube.append((f"y{r}", 1-forward))
                if forward or (l and r != m):
                    add(j, (2*e-1)*(2*forward-1), (l, r, e), cube)
    return result


def expand(cube):
    """Ordinary squarefree polynomial over independent unbarred variables."""
    poly = {frozenset(): 1}
    for name, bit in sorted(cube):
        new = {m | {name}: c if bit else -c for m, c in poly.items()}
        if not bit:
            new.update(poly)
        poly = new
    return poly


def identity(terms):
    total = Counter()
    for cube, c in terms:
        for m, b in expand(cube).items():
            total[m] += b*c
    assert {m: c for m, c in total.items() if c} == {frozenset(): 1}


def rank(cubes):
    # Rational column reduction after multilinear expansion.
    basis = {}
    for cube in cubes:
        col = {tuple(sorted(m)): Fraction(c) for m, c in expand(cube).items()}
        while col:
            p = max(col)
            a = col[p]
            if p not in basis:
                basis[p] = {m: c/a for m, c in col.items()}
                break
            for m, b in basis[p].items():
                col[m] = col.get(m, 0) - a*b
                if not col[m]:
                    del col[m]
    return len(basis)


def higher(R, C):
    for i, row in enumerate(R):
        j = row[0]
        for cube, (name, sign, block) in C.items():
            if name != j:
                continue
            if block == (i, i+1, 1):
                yield cube, sign
            if block is None:
                if i:
                    yield cube | {(f"y{i}", 1)}, 1
                else:
                    yield cube, 1
                if i+1 != len(R):
                    yield cube | {(f"y{i+1}", 1)}, -1


def check(t):
    R = rows(t)
    C = clauses(R)
    counts = Counter(v for cube in C for v, _ in cube)
    assert len(counts) == 18*t+4 and max(counts.values()) <= 24
    assert len(C) == sum(4+2*len(list(blocks(R, j))) for j in weights(t, 2))
    assert len(C) <= 46*t+6
    for i, row in enumerate(R):
        for pad in product((0, 1), repeat=2):
            ones = set(row) | {f"y{k}" for k in range(1, i+1)}
            ones.update(v for v in counts if v.startswith("p") and pad[int(v[-1])])
            active = [C[cube] for cube in C if all((v in ones) == b for v, b in cube)]
            assert sorted(active) == sorted((j, 1, None) for j in row)
    if t <= 16:
        assert rank(C) == len(C)-1
    masses = {}
    for z in (0, 1, 2, -1, Fraction(1, 3)):
        w = weights(t, z)
        terms = [(cube, s*w[j]) for cube, (j, s, _) in C.items()]
        identity(terms)
        masses[z] = sum(abs(c) for cube, c in terms)
        if z == 2:
            assert all(c for _, c in terms)
        if isinstance(z, int):
            assert 3*abs(w[f"a{t}"])+1 >= 2**t
    assert masses[0] < min(masses[1], masses[2], masses[-1])
    proof = list(higher(R, C))
    assert len(proof) <= 10*len(R)
    assert all(3 <= len(u) <= 4 and any(c <= u for c in C) for u, _ in proof)
    identity(proof)
    print(t, len(counts), len(C), masses[2], masses[0], masses[Fraction(1, 3)], len(proof))


if __name__ == "__main__":
    print("t vars clauses full_mass optimal_integer_mass rational_mass d4_terms")
    for length in (1, 2, 3, 4, 8, 16, 32):
        check(length)
