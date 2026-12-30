"""Exact finite tests of the evaluation lemma, tie rule and register cost."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from random import Random


def rank(rows):
    pivots = {}
    for row in rows:
        work = list(map(Fraction, row))
        for i, u in pivots.items():
            if work[i]:
                work = [x-work[i]*y for x, y in zip(work, u)]
        if any(work):
            j = next(i for i, x in enumerate(work) if x)
            pivots[j] = [x/work[j] for x in work]
    return len(pivots)


def simplex(m, bound):
    if m == 0:
        yield ()
    else:
        for t in range(bound+1):
            for r in simplex(m-1, bound-t):
                yield (t,)+r


def sym(n, row):
    Z = [[0]*n for _ in range(n)]
    for (i, j), a in zip(combinations_with_replacement(range(n), 2), row, strict=True):
        Z[i][j] = Z[j][i] = a
    return Z


def block(Z, m):
    return tuple(v for row in Z[:m] for v in row[:m])


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def ev(Z, u):
    return tuple(dot(r, u) for r in Z)


def T(t):
    return t*(t+1)//2


def local():
    # Include stars, singletons and dense symmetric matrices.
    tested = 0
    for entries in combinations(range(1, 8), 3):
        rows = [[(a >> i) & 1 for i in range(3)] for a in entries]
        mats = [sym(2, r) for r in rows]
        s = max(rank([ev(Z, u) for Z in mats]) for u in simplex(2, 2))
        assert rank(rows) <= T(s)
        tested += 1
    for n in range(1, 6):
        basis = [sym(n, [int(i == j) for i in range(T(n))]) for j in range(T(n))]
        assert all(rank([ev(Z, v) for Z in basis]) == n
                   for v in product((-1, 0, 1), repeat=n) if any(v))
        assert len(basis)-n == T(n-1)
    print(tested, "small evaluation families, full symmetric equality through order five")


def families():
    rng = Random(77231)
    cases = hidden = rank_hits = 0
    for t in (1, 2, 3, 4):
        m = t+1
        k = t.bit_length()
        n = m+k
        for rep in range(28):
            r = T(t-1)+1+rep % t
            V = []
            for i in range(r):
                row = [rng.randint(-2, 2) for _ in range(T(n))]
                Z = sym(n, row)
                if rep % 4 == 0 and i > 0:
                    for u in range(m):
                        for v in range(m):
                            Z[u][v] = 0
                V.append(Z)
            size = rank([block(Z, n) for Z in V])
            visible = rank([block(Z, m) for Z in V])
            need = max(0, size-T(t-1))
            if visible <= T(t-1):
                hidden += 1
                continue
            # Witnesses in the small simplex. Compute projected kernel dimension
            # as rank of the joint map minus rank of the evaluation.
            found = False
            for w in simplex(m, need):
                a = w+tuple(-(1 << j) for j in range(k))
                images = [ev(Z, a) for Z in V]
                R = rank(images)
                if R >= need:
                    joint = rank([e+block(Z, m) for e, Z in zip(images, V)])
                    assert joint-R <= T(t-1)
                    found = True
                    rank_hits += 1
                    break
            assert found
            cases += 1
    print(cases, "minor tests,", hidden, "projection drops,", rank_hits, "successful contractions")


def perturb():
    # A visible vector orthogonal to BOTH plain square normals with one spare bit.
    Z = [[2, 1], [1, 0]]
    for a in ((0, -1), (1, -1)):
        assert dot(a, ev(Z, a)) == 0
        assert any(ev(Z, a))
        assert dot((1, 0), ev(Z, a)) != 0
    # The simultaneous comparison count 2^k-1 is attained on the register family.
    for k in range(1, 8):
        coeff = tuple(-(1 << i) for i in range(k))
        q = 2**k
        words = [(1,)+tuple((v >> i) & 1 for i in range(k)) for v in range(q)]
        for t in range(q):
            a = (t,)+coeff
            assert [i for i, x in enumerate(words) if dot(x, a) == 0] == [t]
            assert all(dot(x, a) != 0 for i, x in enumerate(words) if i != t)
    print("Plain normal ties and tight register lists through seven spare bits")


def combined():
    rng = Random(492)
    for m, r in ((2, 3), (3, 4), (4, 6)):
        k = r.bit_length()
        n = m+k
        for _ in range(12):
            walls = []
            for _ in range(r):
                entries = [rng.randint(-2, 2) for _ in range(T(n))]
                entries[0] = 1
                walls.append(sym(n, entries))
            for w in simplex(m, r):
                a = w+tuple(-(1 << i) for i in range(k))
                images = [ev(Z, a) for Z in walls]
                if all(any(row) for row in images):
                    break
            else:
                raise AssertionError("all register weights blocked")
            for c in simplex(n, r):
                b = tuple(y-(r+1)*x for x, y in zip(a, c))
                if all(dot(b, v) != 0 for v in images):
                    break
            else:
                raise AssertionError("all perturbations blocked")
            for word in product((0, 1), repeat=n):
                score = dot(a, word)*dot(b, word)
                assert (score == 0) == (dot(a, word) == 0)
                assert score <= 0
            assert sum(w) < 2**k
    print("36 simultaneous lists, each perturbed score checked on every binary word")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    local()
    families()
    perturb()
    combined()
