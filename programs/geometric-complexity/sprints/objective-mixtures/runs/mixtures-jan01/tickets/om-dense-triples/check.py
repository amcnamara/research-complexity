"""Exact checks for the two geometry arguments in this directory.

Use integer masses, with a common row denominator. Test joint identities
including inconsistent predictions and support interpolation. No optimization
or reconstruction of a distribution from its pair readings is used.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random

counts = Counter()
rng = Random(27456)


def loss(j, s, t):
    value = t*(1-s) + (s-t)*j + j*(j-1)//2
    assert value == (j+s-t)*(j+s-t-1)//2 >= 0
    return value


def law_masks(core, triples):
    law = Counter()
    for e, w in triples:
        assert len(set(e)) == 3 and not set(core).intersection(e)
        assert w >= 0
        if w:
            law[frozenset(core) | frozenset(e)] += w
    return law


def moments(k, law):
    p = [0] * k
    P = [[0]*k for _ in range(k)]
    for mask, w in law.items():
        for i in mask:
            p[i] += w
            for j in mask:
                P[i][j] += w
    return sum(law.values()), p, P


def parity():
    laws = []
    for b in range(2):
        laws.append(law_masks([], [(tuple(2*i+u for i, u in enumerate(z)), 1)
                                   for z in product((0, 1), repeat=3) if sum(z)%2 == b]))
    assert not laws[0].keys() & laws[1].keys()
    assert moments(6, laws[0]) == moments(6, laws[1])
    for c in range(3):
        for args in product((0, 1), repeat=8+c):
            s, t, *v = args
            def total(mu):
                return sum(w*loss(sum(v[6:])+sum(v[i] for i in e), s, t)
                           for e, w in mu.items())
            assert total(laws[0]) == total(laws[1])
            counts["parity words"] += 1
    # Change a single triple at an arbitrarily small weight, for both laws.
    for den in (1, 10**100):
        for e in combinations(range(6, 13), 3):
            twin = []
            for law in laws:
                new = Counter({z: den*w for z, w in law.items()})
                new[frozenset(e)] += 1
                twin.append(moments(13, new))
            assert twin[0] == twin[1]
            tot, _, P = twin[0]
            assert max(max(P[i]) for i in range(6, 13)) == 1
            assert tot == 4*den+1 and all(P[i][j] == 0 for i in range(6) for j in range(6, 13))
            counts["sparse twin perturbations"] += 1


def allocations(q, m):
    if m == 0:
        yield []
        return
    L = max(q)
    for j in range(m):
        light = [min(L, max(0, m*x-j*L)) for x in q]
        A = [min(x, light[i], L-max(light[:i], default=0)) for i, x in enumerate(q)]
        residual = [x-a for x, a in zip(q, A)]
        assert min(residual) >= 0 and min(A) >= 0
        for rest in allocations(residual, m-1):
            yield [A] + rest


def hbranch(k, law, c):
    den, p, P = moments(k, law)
    assert den > 0
    M = [den]+sorted(p, reverse=True)
    all_lists = []
    for d in range(4):
        b = [min(den, 16*max(0, x-M[c+d+1])) for x in p]
        q = [min(t, den-x) for t, x in zip(b, p)]
        for A in allocations(q, d):
            all_lists.append((b, q, A))
    assert len(all_lists) == 10
    for b, q, A in all_lists:
        d = len(A)
        if 16*(M[c+d]-M[c+d+1]) < den:
            continue
        if any(sum(x > 0 for x in row) > 1 for row in A):
            continue
        if any(sum(row[i] for row in A) != q[i] for i in range(k)):
            continue
        H = {i for i, x in enumerate(b) if x == den}
        assert set(b) <= {0, den} and len(H) == c+d
        # A zero position is indexed by k, which has word value zero.
        inds = [next((i for i, x in enumerate(row) if x), k) for row in A]
        assert len(set(inds)-{k}) == sum(i != k for i in inds)
        assert all(i == k or i in H for i in inds)
        bare = Counter()
        for mask, w in law.items():
            e = (mask-H) | {k+a for a, i in enumerate(inds) if i == k or i in mask}
            assert len(e) == 3
            bare[frozenset(e)] += w
        _, y, Q = moments(k+3, bare)
        for i, j in combinations(range(k), 2):
            assert Q[i][j] == min(den-b[i], den-b[j], P[i][j])
        for a, row in enumerate(A):
            assert sum(row) == den-y[k+a]
            for j in range(k):
                rem = sum(min(row[i], den-b[j], p[j]-P[i][j]) for i in range(k))
                assert rem == y[j]-Q[k+a][j]
            for l in range(d):
                both = sum(min(row[i], A[l][j], den-p[i]-p[j]+P[i][j])
                           for i in range(k) for j in range(k))
                assert both == den-y[k+a]-y[k+l]+Q[k+a][k+l]
        assert not any(y[k+d:])
        counts["gap "+str(d)] += 1
        return H, inds, bare
    raise AssertionError("no correct omission branch")


def verify_payment(k, H, inds, bare, col):
    s, t, v, guesses, roles = col
    d = len(inds)
    v = list(v) + [0]
    true = [int(i in H)*v[i] for i in range(k)] + [-v[i] for i in inds]
    pred = [guesses[i]*v[i] for i in range(k)] + [-v[i] for i in roles]
    err = [int((i in H) != guesses[i]) for i in range(k)] + [
        int(a != b) for a, b in zip(inds, roles)]
    delta = [a-b for a, b in zip(true, pred)]
    shift = s+1-t + sum(pred)
    counts["negative shifts"] += int(shift < 0)
    counts["repeated guesses"] += int(len(set(roles)) < d)
    K = k+8
    den, _, _ = moments(k+3, bare)
    pairs = list(combinations(range(k+d), 2))
    def phi(a):
        return (s-t)*a + a*(a-1)//2
    singles = [2*e + phi(a)-phi(b) for e, a, b in zip(err, true, pred)]
    double = [err[i]+err[j]+true[i]*true[j]-pred[i]*pred[j] for i, j in pairs]
    assert min(singles+double) >= 0
    support = [0]*(k+d)
    joint = [0]*len(pairs)
    light = [[0]*k for _ in support]
    expected = forecast = 0
    for e, w in bare.items():
        Y = [int(i in e) for i in range(k)]
        X = [1]*k + [int(k+a not in e) for a in range(d)]
        for i, val in enumerate(X):
            support[i] += w*val
            for j, bit in enumerate(Y):
                light[i][j] += w*val*bit
        for z, (i, j) in enumerate(pairs):
            joint[z] += w*X[i]*X[j]
        base = sum(a*b for a, b in zip(Y, v))
        J = base + sum(a*b for a, b in zip(X, true))
        guessed = base + sum(a*b for a, b in zip(X, pred))
        N = base + sum(v[i] for a, i in enumerate(roles) if k+a in e)
        n, l = (N, shift) if shift >= 0 else (3-N, -shift)
        payment = int(n in (0, 3)) if l == 0 else (l-1)*(l-2)//2 + (l-1)*n + comb(n, 2)
        assert payment == loss(guessed, s, t)
        expected += w*loss(J, s, t)
        forecast += w*payment
    left = [(K-2)*p for p in support]
    paid = forecast + sum(x*y for x, y in zip(support, singles))
    for p, a, (i, j) in zip(joint, double, pairs):
        paid += p*a
        left[i] -= p
        left[j] -= p
    for i, row in enumerate(light):
        for j, mass in enumerate(row):
            bracket = err[i]+v[j]*delta[i]
            assert bracket >= 0
            paid += mass*bracket
            left[i] -= mass
    assert min(left) >= 0
    paid += sum(x*y for x, y in zip(err, left))
    assert paid == expected + K*sum(x*y for x, y in zip(err, support))
    assert den == sum(bare.values())
    counts["payments"] += 1
    return expected
def rows():
    huge = 10**100
    for c in range(4):
        k = 3*(c+3)
        core = tuple(range(c))
        for x in range(4):
            fixed = tuple(range(c, c+x))
            choices = list(combinations(range(c+x, k), 3-x))
            small = [fixed+e for e in choices]
            law = law_masks(core, [(e, huge) for e in small] + [(tuple(range(k-3, k)), 1)])
            yield k, c, law
    for r in (3, 4, 5, 7):
        k = 3*r
        for _ in range(60):
            order = rng.sample(range(k), k)
            core = order[:r-3]
            triples = list(combinations(order[r-3:], 3))
            supply = rng.sample(triples, rng.randint(1, min(len(triples), 20)))
            yield k, r-3, law_masks(core, [(e, rng.choice((1, 2, 3, huge, huge+1)))
                                           for e in supply])
    # Known support with exact ties among omissions.
    k, c = 12, 1
    for weights in product(range(1, 4), repeat=3):
        supply = [((1, 2, 3), 1000)] + [(tuple(j for j in (1, 2, 3) if j != i)+(i+3,), w)
                                        for i, w in enumerate(weights, 1)]
        yield k, c, law_masks((0,), supply)


def column_tests():
    for k, c, law in rows():
        H, inds, bare = hbranch(k, law, c)
        for s, t in product(range(2), repeat=2):
            v = rng.choices(range(2), k=k)
            for guesses, roles in (([int(i in H) for i in range(k)], inds),
                                   (rng.choices(range(2), k=k), rng.choices(range(k+1), k=len(inds))),
                                   ([0]*k, [v.index(1) if 1 in v else k]*len(inds))):
                got = verify_payment(k, H, inds, bare, (s, t, v, guesses, roles))
                actual = sum(w*loss(sum(v[i] for i in m), s, t) for m, w in law.items())
                assert got == actual
        counts["laws"] += 1
    assert all(counts["gap "+str(d)] for d in range(4))


def fiber():
    # One scalar maximum F=max(0,p_0-p_1) and a segment z with two readings,
    # p_2-2F and p_3+F. Thus the split mass has the signed dependence of (5).
    # Duplicate both segment endpoints so different preimages have the same
    # projection. Check the deficit at all these preimages, also on ties.
    masks = tuple(combinations(range(6), 3))
    laws = [law_masks([], [(m, 1)]) for m in masks]
    laws += [law_masks([], [(m, 1), (n, 1)]) for m, n in combinations(masks, 2)]
    den = 4
    for law in laws:
        total, p, _ = moments(6, law)
        r = F(p[0]-p[1], total)
        F0 = max(0, r)
        q0, q1 = F(p[2], total), F(p[3], total)
        bids = q0-2*F0, q1+F0
        cap = max(bids)
        values = {}
        for slots in product(range(den+1), repeat=4):
            if sum(slots) != den:
                continue
            z = F(sum(slots[2:]), den)
            mass = 3-2*(1-z)+z
            assert 1 <= mass <= 5
            for i in range(den+1):
                split = F(i, den)
                reading = (1-z)*q0+z*q1+mass*split*r
                factors = mass*((1-split)*F0+split*(F0-r)) + (
                    (1-z)*(cap-bids[0])+z*(cap-bids[1]))
                assert 3*F0+cap-reading == factors >= 0
                assert values.setdefault((z, split), factors) == factors
                counts["preimages"] += 1
                counts["winning ties"] += int(r == 0 and bids[0] == bids[1] and factors == 0)
        assert min(values.values()) == 0
    assert counts["winning ties"]


def matchings(items):
    if not items:
        yield ()
        return
    for j in range(1, len(items)):
        for rem in matchings(items[1:j]+items[j+1:]):
            yield ((items[0], items[j]),)+rem


def walls():
    # Enumerate all pairings for several surviving and nonsurviving arrays.
    for m in range(3, 6):
        N = 2*m
        pairs = list(matchings(tuple(range(N))))
        assert len(pairs) == product_odd(N)
        for l in range(2, m+1):
            for g in ((0, 2) if l == m else (0,)):
                for noise in (0, 1):
                    E = [[0]*N for _ in range(N)]
                    for i, j in combinations(range(N), 2):
                        if i//2 == j//2:
                            x = g
                        else:
                            x = (-g//2 + (-1)**(i+j)*int(max(i, j) < 2*l))
                        E[i][j] = E[j][i] = x+noise*int(i == 0 and j == 2)
                    success = 0
                    for match in pairs:
                        counts["pairings"] += 1
                        if any(E[i][j]+E[i][a]+E[j][a] != 0
                               for i, j in match for a in range(N) if a not in (i, j)):
                            continue
                        success += 1
                        g0 = F(2*sum(E[0]), 4-N)
                        B = [[-3*g0 if i == j else 2*E[i][j]+g0 for i in range(N)]
                             for j in range(N)]
                        assert all(B[i][a]+B[j][a] == 0 for i, j in match for a in range(N))
                        rows = [i for i in range(N) if any(B[i])]
                        assert len(rows) == 2*l
                        keep = [i for i in range(N) if i not in rows]
                        for i, j, a in combinations(keep, 3):
                            assert E[i][j]+E[i][a]+E[j][a] == 0
                            counts["residual zeros"] += 1
                    counts["surviving"] += success
                    assert F(success, len(pairs)) <= F(comb(m,l)*2**l, comb(N,2*l)*comb(2*l,l))
    for m in range(3, 130):
        for j in range(2, m+1):
            val = F(j*comb(m, j)*2**j, comb(2*m, 2*j)*comb(2*j, j))
            assert m*m*val < 512
            counts["pair cost bounds"] += 1
        for s in range(2, 9):
            assert 2**m*m**(2*s-1) <= comb(2*s, s)**m
            counts["sign bounds"] += 1


def product_odd(n):
    ans = 1
    for j in range(1, n, 2):
        ans *= j
    return ans


def rank(rows):
    """Finite verification of ranks of the displayed geometric subspaces."""
    pivots = {}
    for row in rows:
        row = dict(row)
        while row:
            i = min(row)
            if i not in pivots:
                pivots[i] = {j: F(x, row[i]) for j, x in row.items()}
                break
            factor = row[i]
            for j, x in pivots[i].items():
                row[j] = row.get(j, 0)-factor*x
                if not row[j]:
                    del row[j]
    return len(pivots)


def spaces():
    for m in (1, 2, 4):
        labels = list(product(range(3), range(m), (-1, 1)))
        constraints = []
        for h in range(m):
            # Banks X, Y, Z. The h-th shift sends input j to j+h
            # and changes its sign exactly when it wraps.
            def image(literal):
                bank, i, sign = literal
                if bank < 2:
                    return bank*m+i, sign
                return (i-h)%m, sign*(-1 if i < h else 1)
            equations, onW = [], []
            for triple in combinations(labels, 3):
                bits = [image(z) for z in triple]
                if not any(i == j and a != b for (i, a), (j, b) in combinations(bits, 2)):
                    continue
                equations.append({p: 1 for p in combinations(triple, 2)})
                on_cross = {}
                for (u, i, a), (v, j, b) in combinations(triple, 2):
                    key = (0, i, j) if (u, v) == (0, 1) else (
                        (1, j, i) if (u, v) == (1, 2) else None)
                    if key is not None:
                        on_cross[key] = on_cross.get(key, 0)+a*b
                onW.append({k: x for k, x in on_cross.items() if x})
            assert rank(equations) == comb(6*m, 2)-1-comb(2*m, 2)
            G = [{(0, i, j): -1 if i+h < m else 1, (1, (i+h)%m, j): 1}
                 for i in range(m) for j in range(m)]
            assert rank(onW) == rank(onW+G) == m*m
            for earlier in constraints:
                assert rank(G+earlier) == 2*m*m
                counts["transverse pairs"] += 1
            constraints.append(G)
            counts["tight triples"] += len(equations)
            counts["face spaces"] += 1
    for m in range(2, 6):
        coeffs = list(combinations(range(m), 2)) + [(i,i) for i in range(m)]
        for _ in range(30):
            d = rng.randint(1, len(coeffs))
            # Triangular shifted copies span with these integer shifts.
            Y = [[1 if i == j else rng.randint(-2, 2) if i < j else 0
                  for i in range(m)] for j in range(m)]
            A = [[rng.randint(-2, 2) for _ in range(d)] for _ in range(m)]
            ranks = []
            for i, sign in product(range(m), (-1, 1)):
                matrix = []
                for y, row in zip(Y, A):
                    values = {}
                    for t, (u, v) in enumerate(coeffs[:d]):
                        x = row[t]+sign*(y[v] if u == i else y[u] if v == i else 0)
                        if x:
                            values[t] = x
                    matrix.append(values)
                ranks.append(rank(matrix))
            assert sum(ranks) >= d
            counts["signed pivot sets"] += 1


if __name__ == "__main__":
    parity()
    column_tests()
    fiber()
    walls()
    spaces()
    for key in sorted(counts):
        print(key, counts[key])
