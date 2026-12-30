"""Exact tests for the two face bounds. Run with python3 -B check.py."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, lcm, prod


@lru_cache(None)
def v_bound(s, t):
    return sum(comb(s - (t + j) // 2, s - t) for j in (1, 2))


def envelopes(limit):
    # Scale all fractions by a common denominator for each k.
    den = 1
    harmonic = Q(0)
    checked = equal = 0
    for k in range(1, limit):
        den = lcm(den, k)
        harmonic += Q(1, k)
        assert 2 * harmonic <= k + 1
        r = k - 1
        for s in range(k + 1, limit + 1):
            B = comb(s + r, r)
            best = 0
            for d in range(k, s):
                h = s + r - d
                assert k <= h < s
                A, C = v_bound(s, d), v_bound(s, h)
                # Includes the relaxed d=1, s>2 triples.
                subtotal = sum(
                    min(A * comb(d, i) * (den // (i + 1)),
                        C * comb(h, r - i) * (den // (k - i)))
                    for i in range(k)
                )
                best = max(best, subtotal)
                lhs = subtotal**2 * (k + 1) * harmonic.denominator
                rhs = A * C * B * 2 * harmonic.numerator * den**2
                assert lhs <= rhs
                equal += lhs == rhs
                assert (A * C)**2 * 4**s * 3**r <= 16 * 27**s * 4**r
                checked += 1
            # Test (ii) with a=s-1 and D=k on the incidence envelope.
            # The 1D relaxation from the lift is unnecessary for segments.
            a = s - 1
            if k == 1:
                max_scaled = 3 * den
            else:
                max_scaled = den + best
            assert (max_scaled**4 * 4**a * k**(2*k)
                    <= den**4 * 27**a * 256**k * (a+k)**(2*k))
    print(f"{checked} dimension triples, {equal} equalities on the rational envelope")


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def reduce_rows(rows, n):
    a = [list(map(Q, row)) for row in rows]
    rank = 0
    for j in range(n):
        pivot = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        a[rank] = [x / a[rank][j] for x in a[rank]]
        for i, row in enumerate(a):
            if i != rank and row[j]:
                a[i] = [x - row[j] * y for x, y in zip(row, a[rank])]
        rank += 1
    return rank, a


def solve(rows, rhs):
    n = len(rhs)
    rank, a = reduce_rows([(*r, t) for r, t in zip(rows, rhs)], n)
    return tuple(row[-1] for row in a) if rank == n else None


def dimension(points):
    n = len(points[0]) + 1
    return reduce_rows([(*p, 1) for p in points], n)[0] - 1


def centered(points):
    center = [Q(sum(col), len(points)) for col in zip(*points)]
    return [tuple(x-y for x, y in zip(p, center)) for p in points]


def normals(points):
    # Affine hull is the ambient space, with the origin in its interior.
    d = len(points[0])
    assert dimension(points) == d
    out = set()
    for subset in combinations(points, d):
        a = solve(subset, [1]*d)
        if a and all(dot(a, x) <= 1 for x in points):
            out.add(a)
    return sorted(out)


def faces(points, cuts):
    # Labels can repeat in the image, or can be redundant nonvertices.
    family = {frozenset(range(len(points)))}
    for cut in cuts:
        family |= {face & cut for face in family}
    family.discard(frozenset())
    layers = [[] for _ in range(dimension(points) + 1)]
    for face in family:
        layers[dimension([points[i] for i in face])].append(face)
    return layers


def by_normals(points, rows):
    return faces(points, (frozenset(i for i, x in enumerate(points) if dot(a, x) == 1)
                          for a in rows))


def coordinate_slice(A, k):
    # Enumerate basic feasible points of the polar simplex section.
    s, d = len(A), len(A[0])
    rank = 1 + d - k
    vertices = set()
    for cols in combinations(range(s), rank):
        weights = solve(zip(*[(1, *A[i][k:]) for i in cols]), [1] + [0]*(rank-1))
        if weights and min(weights) >= 0:
            v = [Q(0)] * s
            for j, w in zip(cols, weights):
                v[j] = w
            vertices.add(tuple(v))
    Y = sorted(vertices)
    assert dimension(Y) == s - rank
    polar = [tuple(dot(v, col) for col in list(zip(*A))[:k]) for v in Y]
    # Only dimensions below k are used. A face of dimension i has a
    # relative-interior support of size at most rank+i, hence at most d.
    # Intersect all coordinate faces of the simplex up to that size.
    layers = [set() for _ in range(k)]
    supports = [frozenset(i for i, x in enumerate(v) if x) for v in Y]
    for size in range(1, d+1):
        for subset in combinations(range(s), size):
            allowed = frozenset(subset)
            F = frozenset(i for i, S in enumerate(supports) if S <= allowed)
            if not F or frozenset.union(*(supports[i] for i in F)) != allowed:
                continue
            dim = dimension([Y[i] for i in F])
            if dim < k:
                layers[dim].add(F)
    return polar, layers


def transfer(lift, image, rows):
    # Check same-dimensional pieces and count faces without a whole-face lift.
    layers = by_normals(image, rows)
    misses = 0
    for i, targets in enumerate(layers[:-1]):
        used = set()
        for F in targets:
            witnesses = [G for G in lift[i] if G <= F and
                         dimension([image[j] for j in G]) == i]
            assert witnesses and not used.intersection(witnesses)
            used.update(witnesses)
            misses += not any(all(G & v for v in layers[0] if v <= F)
                              for G in witnesses)
    return list(map(len, layers[:-1])), misses


def interpolate(A, d, lift, points):
    # For these examples try small rational outward perturbations, then
    # check transport of each old face separately via its tight indices.
    s = len(A)
    for base in range(2, 12):
        rhs = [1 + Q(base**j, 10000 * base**s) for j in range(s)]
        vertices = {}
        for B in combinations(range(s), d):
            x = solve([A[j] for j in B], [rhs[j] for j in B])
            if x and all(dot(a, x) <= t for a, t in zip(A, rhs)):
                vertices.setdefault(x, set()).update(B)
        if all(len(B) == d for B in vertices.values()):
            break
    else:
        raise AssertionError("no simple perturbation")
    assert vertices
    for i, old in enumerate(lift[:-1]):
        new = set()
        for face in old:
            tight = {j for j, a in enumerate(A)
                     if all(dot(a, points[l]) == 1 for l in face)}
            choices = {C for B in vertices.values()
                       for C in combinations(sorted(B & tight), d-i)}
            assert choices and not choices.intersection(new)
            new.update(choices)

    for base in range(2, 201):
        u = [base**j for j in range(d)]
        if len(set(dot(u, v) for v in vertices)) != len(vertices):
            continue
        data = []
        for v, tight in vertices.items():
            B = sorted(tight)
            z = solve(zip(*(A[j] for j in B)), u)
            assert z
            if 0 in z:
                break
            coeffs = [Q(0)]*s
            for j, c in zip(B, z):
                coeffs[j] = c
            data.append((dot(u, v), coeffs, v))
        if len(data) == len(vertices):
            break
    else:
        raise AssertionError("no generic objective")
    for score, z, _ in data:
        for other, _, w in data:
            assert score - other == sum(c * (t - dot(a, w))
                                        for c, a, t in zip(z, A, rhs))
    total = 0
    for sign, q in [(1, d//2), (-1, (d-1)//2)]:
        small = 0
        for score, z, _ in data:
            S = [j for j, c in enumerate(z) if sign*c < 0]
            if len(S) <= q:
                small += 1
            assert prod(z[j] for j in S)
            for other, w, _ in data:
                if sign*score < sign*other:
                    assert prod(w[j] for j in S) == 0
        assert small <= comb(s-d+q, q)
        total += small
    assert total == len(vertices) <= v_bound(s, d)
    return total


def example(name, points, ks):
    pts = centered(points)
    A = normals(pts)
    s, d = len(A), len(pts[0])
    lift = by_normals(pts, A)
    simple = interpolate(A, d, lift, pts)
    print(f"{name}, s={s}, d={d}, vertices {len(lift[0])} -> {simple}")
    for k in ks:
        h = s + k - d - 1
        P = [v[:k] for v in pts]
        polar, dual_lift = coordinate_slice(A, k)
        rows = normals(P)
        assert set(rows) <= set(polar)
        assert all(dot(w, x) <= 1 for w in polar for x in P)
        fs, missed = transfer(lift, P, rows)
        gs, _ = transfer(dual_lift, polar, P)
        assert fs == gs[::-1]
        for t, layers in [(d, lift[:-1]), (h, dual_lift)]:
            for j, faces_j in enumerate(layers):
                assert (j+1)*len(faces_j) <= v_bound(s, t)*comb(t, j)
        H = sum(Q(1, i) for i in range(1, k+1))
        assert sum(fs)**2 <= v_bound(s, d)*v_bound(s, h)*comb(s+k-1, k-1)*2*H/(k+1)
        if name == "simplex over square pyramid" and k == 3:
            assert fs == [5, 8, 5] and missed == 1
        print(f"  k={k}, proper counts={fs}, no whole-face lift={missed}")


def slack_case():
    # x=y, 0≤x≤1, u≥0, v free. The slack map drops v and repeats x.
    def slacks(x, y, u, v):
        assert x == y
        return x, 1-x, u, x

    for x in [Q(0), Q(2, 5), Q(1)]:
        for v in [-10**6, 0, 10**6]:
            w = slacks(x, x, 0, v)
            assert min(w) >= 0 and sum(w) < 3
            tail = slacks(x, x, 10**6, v)
            assert min(tail) >= 0 and sum(tail) > 3
            section = slacks(x, x, 3-sum(w), v)
            assert min(section) >= 0 and sum(section) == 3
            assert w[0] == tail[0] == section[0] == x


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    slack_case()
    example("segment", [(-1,), (1,)], [1])
    example("simplex over square pyramid",
            [(x, y, 0, x*y) for x, y in product((-1, 1), repeat=2)]
            + [(0, 0, 1, 0)], range(1, 5))
    example("cube", list(product((-1, 1), repeat=4)), range(1, 5))
    example("cross polytope",
            [tuple(sign * (j == i) for j in range(4))
             for i in range(4) for sign in (-1, 1)], range(1, 5))
    example("cyclic", [(t, t*t, t**3, t**4) for t in range(1, 9)], range(1, 5))
    envelopes(100)
