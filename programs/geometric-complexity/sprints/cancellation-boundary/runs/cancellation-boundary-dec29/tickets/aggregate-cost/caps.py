"""Five-sheet product source. Contract a tree and reduce the actual lifted relations."""
from itertools import product
from math import gcd

ID = tuple(range(5))
M = (1, 0, 3, 2, 4)
Q = (1, 2, 3, 4, 0)
A = tuple(M[i] for i in Q)
B = tuple(Q[Q[i]] for i in Q)


def inverse(p):
    return tuple(p.index(i) for i in range(5))


def reverse(word):
    return [-i for i in reversed(word)]


def presentation(flags, epsilon):
    # Paths read in travel order, with positive generators numbered from one.
    perms, relations, longitude = [None, M], [], []
    for bit in flags:
        a, b = len(perms), len(perms)+1
        perms.extend([A, B] if bit else [M, M])
        relations += [[a]*3 + [-b]*5, [-1, -a, b, b]]
        longitude += [a]*3 + [-1]*15
    relations.append([1] + (longitude if epsilon > 0 else reverse(longitude))*15)
    inverses = [None] + [inverse(p) for p in perms[1:]]
    # Keep all positive lifted edges except four consecutive lifts in a 5-cycle.
    base = 3 + 2*flags.index(1)
    v, tree = 0, set()
    for _ in range(4):
        tree.add((base, v))
        v = B[v]
    assert len(tree) == 4
    index = {e: j for j, e in enumerate(e for e in product(range(1, len(perms)), ID)
                                         if e not in tree)}
    rows = []
    for word in relations:
        for root in ID:
            v = root
            row = [0]*len(index)
            for g in word:
                if g < 0:
                    v = inverses[-g][v]
                col = index.get((abs(g), v))
                if col is not None:
                    row[col] += 1 if g > 0 else -1
                if g > 0:
                    v = perms[g][v]
            assert v == root
            rows.append(row)
    return rows


def smith(mat):
    """Euclidean operations, insisting each pivot divides the remaining block."""
    rows = [v[:] for v in mat]
    n = len(rows[0])
    diag = []
    for k in range(n):
        pivot = next(((i, j) for i in range(k, len(rows)) for j in range(k, n)
                      if rows[i][j]), None)
        if pivot is None:
            break
        i, j = pivot
        rows[k], rows[i] = rows[i], rows[k]
        for row in rows:
            row[k], row[j] = row[j], row[k]
        while True:
            swap = False
            for i in range(k+1, len(rows)):
                if rows[i][k]:
                    q = rows[i][k] // rows[k][k]
                    rows[i] = [a-q*b for a, b in zip(rows[i], rows[k], strict=True)]
                    if rows[i][k]:
                        rows[i], rows[k] = rows[k], rows[i]
                        swap = True
                        break
            if swap:
                continue
            for j in range(k+1, n):
                if rows[k][j]:
                    q = rows[k][j] // rows[k][k]
                    for row in rows:
                        row[j] -= q*row[k]
                    if rows[k][j]:
                        for row in rows:
                            row[j], row[k] = row[k], row[j]
                        swap = True
                        break
            if swap:
                continue
            bad = next((row for row in rows[k+1:] if any(x % rows[k][k] for x in row[k+1:])), None)
            if bad is None:
                break
            rows[k] = [a+b for a, b in zip(rows[k], bad, strict=True)]
        diag.append(abs(rows[k][k]))
    assert all(b % a == 0 for a, b in zip(diag, diag[1:]))
    return n-len(diag), [d for d in diag if d != 1]


def expected(r, sign):
    k = abs(1-225*sign*r)//2
    assert gcd(3, k) == 1
    if r == 1:
        return 0, [k, 3*k]
    return 2*r-2, [3]*(r-2) + [3*k]*2


if __name__ == "__main__":
    assert __debug__
    tested = 0
    for width in range(1, 6):
        for flags in product((0, 1), repeat=width):
            if not sum(flags) % 2:
                continue
            for sign in (-1, 1):
                result = smith(presentation(flags, sign))
                assert result == expected(sum(flags), sign), (flags, sign, result)
                tested += 1
    print(tested, "lifted presentations passed")
    for r in (1, 3, 5, 7):
        print("odd active caps", r, "rank and torsion factors", [expected(r, e) for e in (-1, 1)])
