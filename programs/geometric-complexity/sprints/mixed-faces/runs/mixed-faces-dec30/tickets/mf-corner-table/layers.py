"""Rational replay of shared and local coefficients on sparse layers."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def transpose(x):
    return list(zip(*x))


def matmul(a, b):
    cols = transpose(b)
    return [[sum(u*v for u, v in zip(r, c)) for c in cols] for r in a]


def subtract(a, b):
    return [[x-y for x, y in zip(u, v)] for u, v in zip(a, b)]


def masks(m, rng):
    # A smaller prime suffices in this replay. Check the required row
    # sums directly. Include linear polynomials with a common root.
    q = 1031
    polynomials = [(0, i, 0) if i < 3 else (i, rng.randrange(q), rng.randrange(q))
                   for i in range(m)]
    counts = [Counter() for _ in range(m)]
    for h in range(q):
        block = defaultdict(list)
        for i, (a, b, c) in enumerate(polynomials):
            block[(a+b*h+c*h*h) % q].append(i)
        for J in block.values():
            for i in J:
                counts[i][frozenset(J)] += 1
    return counts


def kernel(bad, masks):
    m = len(masks)
    matrix = [[F(0)]*m for _ in range(m)]
    law = {}
    for a in bad:
        kept = {J: n for J, n in masks[a].items() if J & bad == {a}}
        total = sum(kept.values())
        law[a] = {J: F(n, total) for J, n in kept.items()}
        for J, weight in law[a].items():
            for i in J:
                matrix[i][a] += weight
    for i, row in enumerate(matrix):
        if i in bad:
            assert row[i] == sum(row) == 1
        else:
            assert sum(row) <= F(1, 32)
    return matrix, law


def price_row(H, k, tests, masks):
    """Build one row of the factorization for one label group, scaled by 4."""
    m = len(H)
    pos = range(m)
    counts = [[sum(x < 0 for x in line) for line in a] for a in (H, transpose(H))]
    C = [[4*H[i][b]+2*(counts[0][i] > 0)+2*(counts[1][b] > 0)+1
          for b in pos] for i in pos]
    assert all(1 <= c <= 9 for r in C for c in r)
    bad = [set().union(*(Q for side, Q in tests if s == side and len(Q) < 4*k))
           for s in range(2)]
    (A, left), (B, right) = [kernel(S, masks) for S in bad]
    L = subtract(C, matmul(A, C))
    R = subtract(C, matmul(C, transpose(B)))
    W = subtract(L, matmul(L, transpose(B)))
    assert W == subtract(R, matmul(A, R))
    assert all(x >= 0 for mat in (W, L, R) for row in mat for x in row)

    # Each local key denotes a fixed column function selected without H or Q.
    local = []
    for side, Q in tests:
        M, c, rem, rows, cols = ((transpose(H), transpose(C), transpose(R), right, left)
                                 if side else (H, C, L, left, right))
        d, e = counts[side], counts[1-side]
        P = [8*n-2*k*(n > 0) for n in d]
        beta = [1+2*(n > 0) for n in e]
        out = defaultdict(F)
        for l, law in cols.items():
            for J, prob in law.items():
                for i in pos:
                    out["other", J, i] += prob * rem[i][l]
        large = len(Q) >= 4*k
        for a, law in rows.items():
            for J, prob in law.items():
                if large or a not in Q:
                    for b in pos:
                        out["own", J, b] += prob*c[a][b]
                else:
                    for b in pos:
                        out["many", J, b] += prob*c[a][b]
                        out["none", J, b] += prob*(4-beta[b])
                        out["noneComp", J, b] += prob*8*(M[a][b] == 1)
                    out["miss", J, a] += prob*(8*m-P[a])
        if large:
            # Write the affine remainder as literals at the supporting minima.
            u = [P[i]-8*m*(i in Q) for i in pos]
            v = [(len(Q)-k)*beta[b]-sum(4*M[a][b]+beta[b] for a in Q) for b in pos]
            constant = sum(8*(m-d[a]) for a in Q)
            for name, terms in (("U", u), ("V", v)):
                constant += sum(sorted(terms)[:k])
                cut = sorted(terms)[k-1]
                for i, x in enumerate(terms):
                    out[name, None, i] += max(x-cut, 0)
                    out[name+"c", None, i] += max(cut-x, 0)
            out["U", None, 0] += constant
            out["Uc", None, 0] += constant
            assert constant >= 0
        else:
            for i in pos:
                out["U", None, i] += P[i]*(i not in Q)
                out["V", None, i] += (len(Q)-k)*beta[i]
        assert min(out.values()) >= 0
        local.append({key: value for key, value in out.items() if value})
    return W, local


def column(key, U, V):
    kind, J, i = key
    if J is None:
        return int((i in (U if kind[0] == "U" else V)) != kind.endswith("c"))
    if kind == "other":
        return (i in U)*len(V & J)
    c = len(U & J)
    if kind == "own":
        return c*(i in V)
    if kind == "many":
        return max(0, c-1)*(i in V)
    if kind == "miss":
        assert i in J
        return int(c > 0 and i not in U)
    assert kind in ("none", "noneComp")
    return int(c == 0 and ((i in V) == (kind == "none")))


def check(H, k, tests, masks, pairs):
    W, local = price_row(H, k, tests, masks)
    events = Counter()
    for j, (side, Q) in enumerate(tests):
        M = transpose(H) if side else H
        for X, Y in pairs:
            shared = sum(W[a][b] for a in X for b in Y)
            U, V = (Y, X) if side else (X, Y)
            got = shared + sum(w*column(key, U, V) for key, w in local[j].items())
            exact = len(M)*len(U ^ Q)
            for a in U ^ Q:
                exact += (1 if a in Q else -1)*sum(h for b, h in enumerate(M[a]) if b not in V)
            assert got == 4*exact
            events["prices"] += 1
            events["winners"] += exact == 0
            events["large"] += len(Q) >= 4*k
            events["shared positive"] += shared > 0
            events["multi-hit"] += any(key[0] == "many" and column(key, U, V) > 0
                                       for key in local[j])
    return events


if __name__ == "__main__":
    rng = Random(2718)
    result = Counter()
    for m in (2, 3):
        family = masks(m, rng)
        for k in range(1, m):
            words = list(map(frozenset, combinations(range(m), k)))
            pairs = list(product(words, repeat=2))
            for h in product((-1, 1), repeat=m*m):
                H = [h[i:i+m] for i in range(0, m*m, m)]
                result.update(check(H, k, [(0, words[0]), (1, words[-1])], family, pairs))
    for m in (5, 9, 17):
        family = masks(m, rng)
        for k in range(1, 5):
            def word(size=k):
                return frozenset(rng.sample(range(m), size))

            for _ in range(12):
                H = [[rng.choice((-1, 1)) for _ in range(m)] for _ in range(m)]
                tests = [(0, word()), (1, word()), (rng.randrange(2), word(rng.randint(k, m)))]
                pairs = [(word(), word()) for _ in range(5)]
                pairs.extend([(tests[0][1], word()), (word(), tests[1][1]),
                              (frozenset(range(k)), frozenset(range(k)))])
                result.update(check(H, k, tests, family, pairs))
    print(dict(result))
