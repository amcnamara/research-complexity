"""Whole inventories with only a subset of their designations visible."""
from itertools import combinations, product

from atlas import P, R, ambient_map, apply, combine, deleted_maps, make, scale, sub


def add(a, b):
    return tuple((i+j) % R for i, j in zip(a, b, strict=True))


def translated(A, x):
    return {add(a, x) for a in A}


def lines(g, specs):
    # Each nonempty spec lists scalar multiples in one radical direction.
    zero = (0,)*(2*g-1)
    for direction, scalars in specs:
        if not direction:
            yield (zero,)
        else:
            assert len(direction) == g-1 and scalars[0] == 0
            yield tuple(scale(P*i, (0,)*g + direction) for i in scalars)


def full_symmetries(g, cols, sets):
    """Determine maps by trying images of a deletion basis, then test every slot."""
    cut = max(range(len(cols)), key=lambda i: len(sets[i]))
    inventories = [translated(A, x) for A, x in zip(sets, cols, strict=True)]
    count = 0
    for targets in product(*(s if i != cut else [cols[i]] for i, s in enumerate(inventories))):
        f = deleted_maps(cols, targets, cut)
        if apply(f, cols[cut]) not in inventories[cut]:
            continue
        if not all({apply(f, c) for c in s} == s for s in inventories):
            continue
        if count < 3:
            ambient_map(g, f)
        count += 1
        yield tuple(sub(apply(f, c), c) for c in cols)


def signed_test(cols, rel):
    """Check every assignment to the two copies and the two signs after reduction."""
    solutions = []
    for moves in product((1, -1, 2, -2), repeat=len(cols)):
        for copy in (1, 2):
            coef = [a if j == copy else -a if j == -copy else 0
                    for a, j in zip(rel, moves, strict=True)]
            if any(x % P for x in combine(coef, cols)):
                break
        else:
            solutions.append(moves)
    assert len(solutions) == 4 and all(len(set(sol)) == 1 for sol in solutions)


def run(name, specs, expected):
    g = len(specs)//2
    cols, rel = make(g, 2, (1,)*g)
    sets = list(lines(g, specs))
    zero = (0,)*len(cols[0])
    # Compute translation periods separately from the direct map enumeration.
    periods = [{a for a in A if translated(A, a) == set(A)} for A in sets]
    actions = set(full_symmetries(g, cols, sets))
    assert actions == {d for d in product(*periods) if combine(rel, d) == zero}
    signed_test(cols, rel)
    # Compute the normalized relation for every setting, solving for corrections
    # in the basis with the last column removed.
    basis_cols = cols[:-1]
    ident = [tuple(int(i == j) for j in range(len(zero))) for i in range(len(zero))]
    inverse = deleted_maps(cols, ident + [()], len(cols)-1)
    profiles = {}
    for a in product(*sets):
        offset = combine(rel, a)
        correction = apply(inverse, offset)
        assert combine(correction, basis_cols) == offset
        lam = sub(rel, correction + (0,))
        selected = [add(c, v) for c, v in zip(cols, a, strict=True)]
        assert lam[-1] == 1 and combine(lam, selected) == zero
        profiles[a] = lam
    # All partial views of the zero setting, counted by direct group orbits.
    answers = []
    n = len(cols)
    for size in sorted({1, 2, n-1}):
        possible = set(profiles)
        intersection = None
        for visible in combinations(range(n), size):
            def project(a):
                return tuple(a[i] for i in visible)
            orbit = {project(d) for d in actions}
            possible = {a for a in possible if project(a) in orbit}
            residual = {zero}
            for i, H in enumerate(periods):
                if i not in visible:
                    residual = {add(a, b) for a in residual for b in H}
            intersection = residual if intersection is None else intersection & residual
        profiles_here = {profiles[a] for a in possible}
        assert len(possible) == len(actions)*len(profiles_here)
        assert {combine(rel, a) for a in possible} == intersection
        answers.append(len(profiles_here))
    assert answers == expected
    print(name, "settings", len(profiles), "actions", len(actions),
          "residual profiles (one, two, all but one)", answers)


if __name__ == "__main__":
    assert __debug__
    same = ((1,), range(P))
    a = ((1, 0), range(P))
    b = ((0, 1), range(P))
    diagonal = ((-1, 1), range(P))
    fixed = ((), ())
    run("shared", [same]*4, [11, 11, 11])
    run("irregular", [((1,), [0, 1, 3])] + [same]*3, [11, 11, 1])
    run("two pairs", [a, a, b, b, fixed, fixed], [121, 1, 1])
    run("three lines", [a, b, diagonal, fixed, fixed, fixed], [121, 1, 1])
    run("original", [fixed]*3 + [a, diagonal, fixed], [1, 1, 1])
