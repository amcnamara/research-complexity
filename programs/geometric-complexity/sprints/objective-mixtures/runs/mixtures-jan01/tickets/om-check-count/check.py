"""Small exact checks of the zero sets and the ordered configuration count."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def cube(h):
    return tuple(product((0, 1), repeat=h))


def units(h):
    return tuple(tuple(int(i == j) for j in range(h)) for i in range(h))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def loss(s, t, j):
    val = t*(1-s)+(s-t)*j+comb(j, 2)
    assert val == (j+s-t)*(j+s-t-1)//2 >= 0
    return val


def zero_sets():
    # Take intersections in the full word table modulo the unused coordinates.
    for r in (1, 2):
        words = cube(3*r+2)
        masks = list(combinations(range(3*r), r))
        tight = [sum(1 << i for i, (s, t, *v) in enumerate(words)
                     if not loss(s, t, sum(v[j] for j in A))) for A in masks]
        seen = set()
        for z in tight:
            seen |= {x & z for x in seen} | {z}
        assert len(seen) == 2**len(masks)-1
        print("mask size, nonempty supports, distinct zeros", r, 2**len(masks)-1, len(seen))

    # A parity trade and strict inclusions of supports. The same zero set
    # sees three different faces of one segment with a redundant bound.
    ev, od = [tuple((i, 2+j, 4+k) for i, j, k in cube(3) if (i+j+k) % 2 == p)
              for p in range(2)]
    assert not set(ev) & set(od)
    laws = [Counter(ev), Counter(od), Counter(ev+od)]
    for added in ((0, 2, 5), (0, 3, 4)):
        assert added in od
        laws.append(Counter(ev) + Counter({added: 10**40}))
    profiles, faces, codes = [], [], []
    for law in laws:
        profile = []
        for s, t, *v in cube(11):
            profile.append(sum(w*loss(s, t, sum(v[i] for i in A)) for A, w in law.items()))
        profiles.append(profile)
        # Lift coordinate theta in [-1,1], one free line, theta <= 1 repeated.
        # Project to theta * (e_03 - e_02) in pair coordinates.
        slope = sum(w*((0 in A and 2 in A)-(0 in A and 3 in A)) for A, w in law.items())
        face = tuple(a for a in (-1, 1) if a*slope == abs(slope))
        slacks = [(1-a, 1+a, 1-a) for a in face]
        faces.append(face)
        codes.append(tuple(i for i in range(3) if all(x[i] == 0 for x in slacks)))
    assert profiles[0] == profiles[1]
    assert len({tuple(x == 0 for x in row) for row in profiles}) == 1
    assert set(faces) == {(-1,), (1,), (-1, 1)}
    assert len(set(codes)) == len(set(zip(codes, faces))) == 3
    print("parity laws, words per law, zeros per law, faces", len(laws), len(profiles[0]),
          profiles[0].count(0), len(set(faces)))


def thresholds(r, l, m):
    # l free coordinates and m reference positions. The mode bits are
    # arbitrary in the first comparison. Fillers are inactive on every test.
    t = r-2
    h = t+l+m
    assert 1 <= t and h+t <= 3*r
    all_columns = cube(h)
    labelled = set()
    checks = 0
    for alpha in product(range(m+1), repeat=l*t):
        masks, rows = [], []
        for i in range(l):
            for j in range(1, m+1):
                flags = tuple(int(j <= alpha[p*l+i]) for p in range(t))
                switches = {p for p in range(t) if flags[p]}
                mask = switches | {t+i, t+l+j-1} | set(range(h, h+t-len(switches)))
                assert len(mask) == r and max(mask) < 3*r
                masks.append(mask)
                rows.append(flags + units(l)[i] + tuple(-x for x in units(m)[j-1]))
        assert len(set(map(frozenset, masks))) == l*m
        B = set()
        for b in all_columns:
            bits = b[:t+l] + tuple(1-x for x in b[t+l:]) + (0,)*(3*r-h)
            costs = [loss(0, 1, sum(bits[d] for d in A)) for A in masks]
            zero = sum((i+1)*v for i, v in enumerate(costs)) == 0
            assert zero == all(dot(a, b) in (0, 1) for a in rows)
            if zero:
                B.add(b)
            checks += 1
        # Binary column differences force every completed row to be ternary.
        assert all(any(tuple(x+y for x, y in zip(b, e)) in B for b in B) for e in units(h))
        # Decode alpha from which free bits can take both values.
        for p in range(t):
            found = [[] for _ in range(l)]
            for q in range(m+1):
                ref = (1,)*q + (0,)*(m-q)
                choices = [b[t:t+l] for b in B if b[:t] == units(t)[p] and b[-m:] == ref]
                assert choices
                for i in range(l):
                    if len({x[i] for x in choices}) == 2:
                        found[i].append(q)
            assert found == [[alpha[p*l+i]] for i in range(l)]
        labelled.add(tuple(sorted(B)))
    assert len(labelled) == (m+1)**(l*t)
    print("r, free, reference, distinct labelled sets, entries", r, l, m, len(labelled), checks)
    return labelled


def det(P):
    # Minors only through order four.
    if len(P) == 1:
        return P[0][0]
    return sum((-1)**i*x*det(tuple(r[:i]+r[i+1:] for r in P[1:]))
               for i, x in enumerate(P[0]) if x)


def coords(b, P):
    return tuple(Fraction(det(P[:i]+(b,)+P[i+1:]), det(P)) for i in range(len(P)))


def completed_rows(B, P):
    # A row is determined by its bits on the fixed column basis P.
    inverse = [coords(e, P) for e in units(len(P))]
    candidates = [tuple(dot(c, y) for c in inverse) for y in cube(len(P))]
    return tuple(a for a in candidates if all(dot(a, b) in (0, 1) for b in B))


def orbit(B, h):
    # Canonical coordinates for the set of columns, over ordered bases of B.
    keys = []
    for P in combinations(B, h):
        if det(P):
            points = [coords(b, P) for b in B]
            for order in permutations(range(h)):
                keys.append(tuple(sorted(tuple(b[i] for i in order) for b in points)))
    return min(keys)


def matrix_key(A, B):
    # Independent permutations, keeping the zero row first. No transposition.
    table = [tuple(int(dot(a, b)) for b in B) for a in A]
    assert len(set(table)) == len(A) and len(set(zip(*table))) == len(B)
    zero = (0,)*len(B)
    table.remove(zero)
    return min(tuple(sorted(zip(zero, *rows))) for rows in permutations(table))


def small_classes(h):
    # Normalize the row side to contain all unit vectors. Enumerate the
    # possible column sets including zero, then close over all real rows.
    words = cube(h)
    samples = []
    for flags in cube(len(words)-1):
        B = (words[0],) + tuple(b for b, take in zip(words[1:], flags) if take)
        P = next((p for p in combinations(B[1:], h) if det(p)), None)
        if P is not None:
            samples.append((B, P))
    as_sets, as_matrices, pairs = set(), set(), set()
    counts = Counter()
    for B, P in samples:
        A = completed_rows(B, P)
        assert set(units(h)) <= set(A)
        if tuple(b for b in words if all(dot(a, b) in (0, 1) for a in A)) != B:
            continue
        key, mat = orbit(B, h), matrix_key(A, B)
        as_sets.add(key)
        as_matrices.add(mat)
        pairs.add((key, mat))
        counts["closed"] += 1
        counts["fractional"] += any(x.denominator != 1 for a in A for x in a)
        # A new row/column agreeing with old ones on the old block cannot
        # change just the new corner without raising the rank.
        for a, b in product(A, B):
            wrong = 1-int(dot(a, b))
            border = tuple(tuple(p[j] for p in P)+(b[j],) for j in range(h))
            border += (tuple(int(dot(a, p)) for p in P)+(wrong,),)
            assert abs(det(border)) == abs(det(P)) > 0
            counts["corners"] += 1
    assert len(pairs) == len(as_sets) == len(as_matrices)
    print("dimension, spanning, closed, fractional, classes, bad corners", h, len(samples),
          counts["closed"], counts["fractional"], len(pairs), counts["corners"])


def cancellation():
    # The full four-cube is a closed column set. Ten independent outer
    # products suffice. Even testing all six pairs, which span R^4, is unsafe.
    cols, E = cube(4), units(4)
    pairs = tuple(x for x in cols if sum(x) == 2)
    t = (1, 1, 0, 1)
    guard = E[:3]+(t,)
    S = pairs+guard
    assert any(det(P) for P in combinations(pairs, 4)) and abs(det(guard)) == 1

    def lift(b):
        return tuple(b[i]*b[j] for i in range(4) for j in range(i, 4))

    # Recover the missing diagonal, then every off-diagonal follows from pairs.
    partial = [lift(b) for b in pairs if not b[2]]
    assert tuple(sum(c)-u-v-w for c, u, v, w in zip(zip(*partial), lift(E[0]), lift(E[1]),
                                                     lift(t))) == lift(E[3])
    assert len(S) == 10
    failures = []
    for a in product(range(-2, 5), repeat=4):
        # The candidate row is a/2. Multiply the whole quadratic by four.
        pen = sum(dot(a, b)*(dot(a, b)-2) for b in S)
        valid = all(dot(a, b) in (0, 2) for b in cols)
        if pen == 0 and all(dot(a, b) in (0, 2) for b in pairs) and not valid:
            failures.append(a)
        assert valid == (pen == 0 and all(dot(a, b) in (0, 2) for b in guard))
    assert (1, 1, 1, 1) in failures
    print("half-grid rows and false positives under pair tests", 7**4, len(failures))


if __name__ == "__main__":
    zero_sets()
    small = thresholds(3, 2, 1)
    merging = {orbit(B, 4) for B in small}
    assert len(merging) < len(small) <= len(merging)*2**16
    print("four-dimensional threshold sets, classes", len(small), len(merging))
    thresholds(3, 3, 4)
    thresholds(4, 2, 2)
    thresholds(5, 2, 2)
    for dimension in (1, 2, 3):
        small_classes(dimension)
    cancellation()
