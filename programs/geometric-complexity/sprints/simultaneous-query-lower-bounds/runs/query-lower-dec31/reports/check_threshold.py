"""Exact finite checks of charged labels and their replacement, no random tests."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb


def words(r):
    return list(product((-1, 1), repeat=r))


def norm(x):
    return tuple(x[0]*v for v in x)


def flips(x, positions):
    return tuple(-a if i in positions else a for i, a in enumerate(x))


def parts(x, a):
    if norm(x) != norm(a):
        return [(x, 1)]
    return [(flips(x, (0,)), 1), (flips(x, (1,)), 1), (flips(x, (0, 1)), -1)]


def triple(x, y, a, b):
    # Keep the three assignments to the two endpoints and the constant event
    # separate until checking they use disjoint projective labels.
    left = [(z+b, c) for z, c in parts(x, a)]
    right = [(a+z, c) for z, c in parts(y, b)]
    common = [(a+b, -1)]
    groups = [[(norm(z), c*z[0]) for z, c in g] for g in (left, right, common)]
    all_terms = sum(groups, [])
    assert len(dict(all_terms)) == len(all_terms)
    assert tuple(sum(c*z[i] for z, c in all_terms) for i in range(len(x+y))) == x+y
    return groups


def patterns():
    counts = Counter()
    # At width two, a double flip preserves the projective label.
    assert norm(flips((1, 1), (0, 1))) == (1, 1)
    for r in (3, 4, 5):
        ref = (1,)*r
        signs = words(r)
        for x, y in product(signs, repeat=2):
            groups = triple(x, y, ref, ref)
            counts[sum(map(len, groups))] += 1
        reps = [(1,)+z for z in words(2*r-1)]
        for a, b in combinations(reps, 2):
            j = next(i for i in range(2*r) if a[i] != b[i])
            for h, k in product((-1, 1), repeat=2):
                # Doubled coefficients forced by entries zero and j.
                p, q = h+k*a[j], h-k*a[j]
                assert p*q == 0
                counts["two"] += 1
    # Without the exceptional rule the first and constant labels coincide.
    assert len({norm(ref+ref), norm(ref+signs[1]), norm(ref+ref)}) < 3
    print("number of labels and two-column tests", dict(counts))


def rank(vectors):
    base = {}
    for x in vectors:
        v = list(map(Fraction, x))
        for i in sorted(base):
            if v[i]:
                v = [a-v[i]*b for a, b in zip(v, base[i])]
        j = next((i for i, a in enumerate(v) if a), None)
        if j is not None:
            base[j] = [a/v[j] for a in v]
    return len(base)


def moment(t, m):
    return tuple(t**i for i in range(m))


def events():
    # Twelve output lines in ten dimensions. Six of the edges are loops.
    # At a vertex the two directions of each ordinary pair use distinct lines.
    r, n, u = 3, 3, 10
    edges = list(product(range(n), repeat=2)) + [(v, v) for v in range(n)]
    y = [moment(e+1, u) for e in range(len(edges))]
    assert all(rank(L) == u for L in combinations(y, u))
    M = len(edges)
    ids = [Counter() for _ in range(n)]
    pool = [z for z in words(r) if z[0] == 1]
    q = len(pool)
    refs = {}
    for e, (v, w) in enumerate(edges):
        if v != w:
            for j in (v, w):
                z = pool[sum(ids[j].values()) % q]
                ids[j][z] += 1
                refs[e, j] = z
    for c in ids:
        assert max(c.values())-min(c.values()) <= 1
    address, split = defaultdict(set), defaultdict(set)
    requests = list(product(words(r), repeat=n))
    tot = 0
    for h, z in enumerate(requests):
        # This is the actual binary request on the distinguished section.
        a = (1,) + tuple((s+1)//2 for b in z for s in b)
        target = (a[0],) + tuple(2*s-a[0] for s in a[1:])
        assert target == (1,) + sum(z, ())
        groups = defaultdict(list)
        for e, (v, w) in enumerate(edges):
            j, k = sorted((v, w))
            label = norm(z[j]+z[k] if j != k else z[j])
            address[j, k, label].add(h)
            assigned = []
            if v == w:
                assigned = [((v, z[v]), [(norm(z[v]), z[v][0])])]
            else:
                g = triple(z[v], z[w], refs[e, v], refs[e, w])
                assigned = list(zip(((v, z[v]), (w, z[w]), "all"), g))
            coord = z[v] if v == w else z[v]+z[w]
            for key, entries in assigned:
                groups[key].extend((e, lab, c) for lab, c in entries)
            # Compare all scalar data coefficients across the output vector.
            tse = [a for _, g in assigned for a in g]
            for t, c in enumerate(coord):
                recovered = sum(s*b[t] for b, s in tse)
                for j in range(u):
                    assert recovered*y[e][j] == c*y[e][j]
                    tot += 1
        assignments = sum(groups.values(), [])
        assert len(assignments) == len({(e, l) for e, l, c in assignments if c})
        assert len(assignments) <= 3*M+4*M/q+2*n
        for key, data in groups.items():
            split[key, tuple(data)].add(h)
    assert len(split) == 1+n*2**r
    for family, bound in [(address, q), (split, 1)]:
        ratios = [Fraction(len(L & R)*len(requests), len(L)*len(R))
                  for L, R in combinations(family.values(), 2)]
        assert max(ratios) == bound
    print("event counts, coefficient checks and worst joint ratios",
          len(address), len(split), tot, q, 1)


def masks():
    # In a split coordinate model the first k entries are the mask projection.
    k = 4
    cols = [moment(i, k) for i in range(1, 2*k+1)]
    checked = 0
    for m in range(1, k+1):
        for subset in combinations(cols, m):
            assert rank(subset) == m
            checked += 1
    basis = [z+(0,) for z in cols[:k]]
    signal = [(0,)*k+(1,)]
    for z in cols[k:]:
        assert rank(basis+[z+(1,)]) == k+1
        assert rank(basis+[z+(1,)]+signal) == k+1
    # A repeated mask would expose one signal in two reads.
    assert rank([basis[0], cols[0]+(1,)]+signal) == 2
    print("independent mask sublists, cleanups at k+1", checked, len(cols)-k)


def trims():
    steps = 0
    for m in range(9):
        for w in product(range(4), repeat=m):
            v = Counter(w)
            b = max(v.values(), default=0)
            assert (m-b)**2 <= m*m-sum(z*z for z in v.values())
            steps += 1
    moments = 0
    for n in range(2, 17):
        for s in range(n+1):
            # Number of images of a fixed s-set landing back in itself.
            count = sum(2**j*comb(s, j)*comb(n-s, s-j) for j in range(s+1))
            assert count*n**s <= comb(n, s)*(n+s)**s
            moments += 1
    print("plurality tests, permutation moments", steps, moments)


def sizes():
    count = 0
    for b in (60, 90, 130, 256, 512, 1024):
        n = 2**b
        u = 4*n
        for t in (n, 2**(3*b//2), (n//b)**2):
            for A in (1, 4, 16):
                r = ((u**3//(A*t)).bit_length()-1)//2-2
                N = (u-1)//r
                D = (A*t+N-1)//N
                M = N*D
                k = 4*M+32*t
                assert r >= 3 and 2*D <= u and A*t <= M < A*t+N
                assert 32*n**3+M*2**(2*r-1)+k <= u**3
                assert u+2*k <= u**2
                assert 2*u**4 < n**8
                count += 1
    print("parameter choices", count)


if __name__ == "__main__":
    patterns()
    events()
    masks()
    trims()
    sizes()
