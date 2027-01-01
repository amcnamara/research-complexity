"""Finite rational fixtures for the matching faces and the explicit radius.

The network is insertion on small lists. Tests use prescribed law families,
matching faces and displayed perturbations only. Run with 'python3 -B'.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb

from check import matchings, moments, rank

counts = Counter()


def tr(A):
    return tuple(zip(*A))


def mat(N, f):
    return tuple(tuple(f(i, j) for j in range(N)) for i in range(N))


def gates(p):
    keys = [i+1 for i in p]
    wire = []
    for k in range(1, len(p)):
        for i in reversed(range(k)):
            a, b = keys[i:i+2]
            c, d = min(a, b), max(a, b)
            assert c+d == a+b and (a-c)*(b-c) == 0
            keys[i:i+2] = c, d
            wire.append((i, a, b, c, d))
    assert keys == list(range(1, len(p)+1))
    return wire


def returned(p, values, trace):
    row = list(values)
    for i, a, b, c, d in reversed(gates(p)):
        U, V = row[i:i+2]
        assert a != b
        A, B = (U, V) if a == c else (V, U)
        for u, v, x, y in zip(U, V, A, B):
            assert max(abs(u), abs(v)) <= F(1, 2)
            assert max(abs(x-u), abs(y-v)) <= a-c
            assert max(abs(x-v), abs(y-u)) <= b-c
        trace.append((i, a, b, c, d, U, V, A, B))
        row[i:i+2] = A, B
    assert row == [values[j] for j in p]
    return row


def transport(p, Z):
    N = len(p)
    trace = []
    first = returned(p, Z, trace)
    A = mat(N, lambda i, j: Z[i][j]-first[i][j])
    second = tr(returned(p, tr(A), trace))
    B = mat(N, lambda i, j: A[i][j]-second[i][j])
    assert B == mat(N, lambda i, j: Z[i][j]-Z[p[i]][j]-Z[i][p[j]]+Z[p[i]][p[j]])
    return B, trace


def permutations_check():
    for N in (4, 6):
        Z = mat(N, lambda i, j: F((i*N+j) % 13 - 6, 24))
        for p in permutations(range(N)):
            transport(p, Z)  # Only the two transport equations, before imposing symmetry.
            counts["permutation transports"] += 1


def face(pairs, signs, w):
    m = len(pairs)
    labels = sorted((i, a, s) for a, pair in enumerate(pairs) for i, s in zip(pair, (1, -1)))
    p = tuple(j for i, j in sorted((i, j) for x, y in pairs for i, j in ((x, y), (y, x))))
    u = dict(zip(combinations(range(m), 2), signs, strict=True))

    def entry(i, j):
        _, a, s = labels[i]
        _, b, t = labels[j]
        if a == b:
            return -s*t*w/2
        return s*t*w*u[tuple(sorted((a, b)))]

    B = mat(2*m, entry)
    Z = mat(2*m, lambda i, j: B[i][j]/4)
    actual, trace = transport(p, Z)
    assert B == actual == tr(B) and all(B[i][i] == -w/2 for i in range(2*m))
    return p, w, Z, B, trace


def laws(p):
    tight, other = [], []
    for e in combinations(range(len(p)), 3):
        (tight if any(p[i] in e for i in e) else other).append(e)
    return tight, other


def triple(v, e):
    return sum(v[i][j] for i, j in combinations(e, 2))


def confirm_face(pairs):
    N = 2*len(pairs)
    l = comb(len(pairs), 2)
    edges = list(combinations(range(N), 2))
    columns = []
    for j in range(l+1):
        signs = tuple(-1 if t == j else 1 for t in range(l))
        p, w, Z, B, trace = face(pairs, signs, F(1))
        v = mat(N, lambda i, j: 6*B[i][j]-w)
        tight, _ = laws(p)
        assert all(triple(v, e) == 0 for e in tight)
        columns.append({e: v[e[0]][e[1]] for e in edges if v[e[0]][e[1]]})
        counts["tight equations"] += len(tight)
    equations = [{edge: 1 for edge in combinations(e, 2)} for e in tight]
    assert rank(columns) == len(edges)-rank(equations) == l+1
    counts["matching ranks"] += 1


def fractional(left, right, α):
    p, w0, Z0, B0, L = left
    q, w1, Z1, B1, R = right
    N = len(p)
    mix = lambda x, y: x*(1-α)+y*α
    w = mix(w0, w1)
    Z = mat(N, lambda i, j: mix(Z0[i][j], Z1[i][j]))
    B = mat(N, lambda i, j: mix(B0[i][j], B1[i][j]))
    D = mat(N, lambda i, j: mix(int(p[i] == j), int(q[i] == j)))
    assert all(sum(row) == 1 for row in D+tr(D))
    assert B == tr(B) and all(B[i][i] == -w/2 for i in range(N))
    ρ = sum(1-D[i][p[i]] for i in range(N))
    near = 16*N*N*ρ <= 1
    T = 0
    for t, (g, h) in enumerate(zip(L, R, strict=True)):
        i, a, b, c, d = (mix(x, y) for x, y in zip(g[:5], h[:5]))
        assert c <= min(a, b) and c+d == a+b
        assert c*c+d*d-a*a-b*b == 2*(a-c)*(b-c)
        if t < len(L)//2:
            T += (a-c)*(b-c)
        if near:
            assert (a < b) == (g[1] < g[2]) and abs(a-b) >= F(1, 2)
            assert min(a, b)-c <= 2*(a-c)*(b-c)
        for u, v, x, y in zip(*(tuple(map(mix, x, y)) for x, y in zip(g[5:], h[5:]))):
            assert max(abs(x), abs(y), abs(u), abs(v)) <= F(1, 2)
            assert max(abs(x-u), abs(y-v)) <= a-c
            assert max(abs(x-v), abs(y-u)) <= b-c
            counts["fractional wire entries"] += 1
    assert 2*T == sum((i+1)**2-mix(i+1, j+1)**2 for i, j in zip(p, q))
    assert T <= N*N*ρ
    ideal, _ = transport(p, Z)
    if near:
        assert max(abs(x-y) for b, r in zip(ideal, B) for x, y in zip(b, r)) <= 6*T
    def corrected(i, j):
        if i == j:
            return -w/2
        if j == p[i]:
            return w/2
        return (ideal[i][j]+ideal[j][i])/2 if near else F(0)
    fixed = mat(N, corrected)
    assert fixed == transport(p, mat(N, lambda i, j: fixed[i][j]/4))[0]
    η = F(1, 1024*N**3)
    change = mat(N, lambda i, j: int(p[i] == j) - (D[i][j]+D[j][i])/2
                 + η*(fixed[i][j]-B[i][j]))
    assert max(abs(x-y) for b, r in zip(fixed, B) for x, y in zip(b, r)) <= 32*N*N*ρ
    tight, other = laws(p)
    gain = sum(triple(change, e) for e in tight)/len(tight)
    worst = max(abs(triple(change, e)) for e in tight+other)
    assert gain-worst/(16*N) >= 5*ρ/(32*N)
    counts["near returns" if near else "far returns"] += 1


def selectors():
    for N in (6, 8):
        pairings = list(matchings(tuple(range(N))))
        n = comb(N//2, 2)
        for pairs in pairings:
            confirm_face(pairs)
        base = face(pairings[0], (1,)*n, F(1))
        for pairs in pairings[1:]:
            second = face(pairs, tuple((-1)**i for i in range(n)), F(1, 3))
            for α in (F(1, 32*N**3), F(1, 2)):
                fractional(base, second, α)


def shift_check():
    # Each literal has only one prescribed mate. In check.py the tight
    # list instead uses all opposites of the same signed bit.
    for l in (1, 2, 4):
        labels = list(product(range(3), range(l), (-1, 1)))
        previous = []
        for h in range(l):
            pairs = [((1, i, -1), (1, i, 1)) for i in range(l)]
            pairs += [((0, i, s), (2, (i+h) % l, -s if i+h < l else s))
                      for i, s in product(range(l), (-1, 1))]
            assert sorted(t for pair in pairs for t in pair) == labels
            rows = []
            for a, b in pairs:
                for c in labels:
                    if c in (a, b):
                        continue
                    row = Counter()
                    for x, y in combinations((a, b, c), 2):
                        if y[0] == 1:
                            x, y = y, x
                        if x[0] == 1 and y[0] != 1:
                            row[y[0], y[1], x[1]] += x[2]*y[2]
                    rows.append({k: v for k, v in row.items() if v})
            graph = [{(0, i, j): -1 if i+h < l else 1, (2, (i+h) % l, j): 1}
                     for i in range(l) for j in range(l)]
            assert rank(rows) == rank(rows+graph) == l*l
            for old in previous:
                assert rank(old+rows) == 2*l*l
                counts["matching graph pairs"] += 1
            previous.append(rows)
            counts["matching graph triples"] += len(rows)


def move(a, b, c):
    A, B = a ^ 1, b ^ 1
    return {tuple(sorted(t)): sign for t, sign in
            [((a, b, c), 1), ((b, B, A), 1), ((a, A, b), -1), ((b, B, c), -1)]}


def fixed_singles(m):
    N = 2*m
    pairs = list(zip(range(0, N, 2), range(1, N, 2)))
    l = comb(m, 2)
    p, w, Z, B, trace = face(pairs, (1,)*l, F(1))
    tight, other = laws(p)
    v = mat(N, lambda i, j: 6*B[i][j]-1)
    anchor = Counter({t: (1 << (len(tight)+20))+(1 << (10+i)) for i, t in enumerate(tight)})
    den, singles, P = moments(N, anchor)
    edges = list(combinations(range(N), 2))
    order = sorted(edges, key=lambda e: P[e[0]][e[1]])
    def check_order(pairsum):
        freq = [pairsum[i][j] for i, j in order]
        assert all(a < b for a, b in zip(freq, freq[1:]))
    check_order(P)
    assert sum(abs(x*len(tight)-den) for x in anchor.values())*32*N <= den*len(tight)
    for a, b, c in (order for t in other for order in permutations(t)):
        e = tuple(sorted((a, b, c)))
        dis = move(a, b, c)
        assert sum(dis.values()) == 0 and sum(map(abs, dis.values())) == len(dis) == 4
        assert all(t in tight or t == e for t in dis)
        μ = anchor.copy()
        μ.update(dis)
        assert min(μ.values()) > 0
        newden, newone, newpair = moments(N, μ)
        assert (newden, newone) == (den, singles)
        assert {(i, j): newpair[i][j]-P[i][j] for i, j in edges if newpair[i][j] != P[i][j]} == {
            tuple(sorted((a, c))): 1, tuple(sorted((a ^ 1, b ^ 1))): 1,
            tuple(sorted((a, a ^ 1))): -1, tuple(sorted((b ^ 1, c))): -1}
        check_order(newpair)
        assert sum(abs(μ[t]*len(tight)-den) for t in tight)*16*N + 16*N*len(tight) <= den*len(tight)
        counts["fixed singles and order"] += 1
        counts["changed atoms max"] = max(counts["changed atoms max"], len(dis))
        if all(i % 2 == 0 for i in e):
            assert sum(x*triple(v, t) for t, x in μ.items()) == 15
            for bits in product((0, 1), repeat=m):
                def mono(t):
                    return int(len({bits[i//2] ^ (i % 2) for i in t}) == 1)
                assert sum(x*mono(t) for t, x in μ.items()) == mono(e)
                counts["positive word charges"] += 1


def switches(m):
    N = 2*m
    pairs = list(zip(range(0, N, 2), range(1, N, 2)))
    block = list(combinations(range(m), 2))
    l = len(block)
    p, *_ = face(pairs, (1,)*l, F(1))
    tight, other = laws(p)
    basis = {}
    for a, b in block:
        c = next(i for i in range(m) if i not in (a, b))
        for sign in (1, -1):
            basis[a, b, sign] = [tuple(sorted((2*a, 2*b+int(sign < 0), 2*c+i))) for i in (0, 1)]
    # Each fixed law is a convex combination of signed axis laws and their reverses.
    signs = list(product((1, -1), repeat=l))
    readings = {}
    for s in signs:
        _, _, _, B, _ = face(pairs, s, F(1))
        v = mat(N, lambda i, j: int(6*B[i][j]-1))
        assert all(triple(v, e) == 0 for e in tight)
        readings[s] = {e: triple(v, e) for e in other}
    for s in signs:
        for num in (1, 2, 3):
            law = Counter()
            for (a, b), sign in zip(block, s):
                for t in basis[a, b, sign]:
                    law[t] += 4+num
                for t in basis[a, b, -sign]:
                    law[t] += 4-num
            den, _, P = moments(N, law)
            assert min(law.values()) > 0 and den == 16*l
            θ = [P[2*a][2*b]-P[2*a+1][2*b]-P[2*a][2*b+1]+P[2*a+1][2*b+1] for a, b in block]
            assert θ == [sign*num*den//(4*l) for sign in s]
            for r in signs:
                score = sum(x*readings[r][e] for e, x in law.items())
                assert score == 6*sum(a*b for a, b in zip(θ, r))-3*den
                diff = 6*num*den//4-3*den
                assert (score == diff) == (r == s) and score <= diff
                for w in (F(0), F(1, 9), F(1, 2), F(1)):
                    # Entire prescribed segments, with both winning and losing endpoints.
                    assert w*score <= max(diff, 0)
                    assert (w*score == max(diff, 0)) == (
                        (w == 0 and num <= 2) or (r == s and (num == 2 or (num == 3 and w == 1))))
                    counts["switch entries"] += 1
            if num == 2:
                counts["tie walls"] += 1


if __name__ == "__main__":
    permutations_check()
    selectors()
    shift_check()
    for m in (3, 4, 5, 6):
        fixed_singles(m)
    for m in (3, 4):
        switches(m)
    for key in sorted(counts):
        print(key, counts[key])
