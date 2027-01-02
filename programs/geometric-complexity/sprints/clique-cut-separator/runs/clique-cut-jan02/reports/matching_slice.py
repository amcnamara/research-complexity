"""Exact small tests for a disjoint-edge section of the full signed grid."""
from itertools import combinations, product
from math import comb


def rank_mod(rows, p=1009):
    pivots = {}
    for v in rows:
        for j in range(len(v)):
            x = v[j]
            if not x:
                continue
            if j not in pivots:
                pivots[j] = [(a*pow(x, -1, p)) % p for a in v]
                break
            v = [(a-x*b) % p for a, b in zip(v, pivots[j])]
    return len(pivots)


def kernel():
    # 2 fixed markers, 2 copies of x, one of not x, y, not y, five fillers.
    R = 4
    k = 3*R
    cuts = [(1, 1, x, x, 1-x, y, 1-y) + (0,)*5 for x, y in product(range(2), repeat=2)]
    edges = list(combinations(range(k), 2))
    rows = []
    for U in combinations(range(k), R):
        if all(sum(S[i] for i in U) in (1, 2) for S in cuts):
            rows.append([int(i in U and j in U) for i, j in edges])
    P = [[2-(R)*(S[i]+S[j])+R*(R-1)*S[i]*S[j] for i, j in edges] for S in cuts]
    assert all(sum(x*y for x, y in zip(row, f)) == 0 for f in P for row in rows)
    assert rank_mod(P) == 4 and rank_mod(rows) == len(edges)-4
    print('tight patterns', len(rows), 'kernel and profile ranks', len(edges)-4, 4)


def sparse(t):
    return [1 << j for j in range(t.bit_length()) if (t >> j) & 1]


def routes(r):
    # Each emission creates an edge with two new endpoints. -1 is always
    # selected, -2 always absent. Controls u,v follow the data.
    u, v = 3*r, 3*r+1
    R = [(2, -1, -1), (-2, u, -1), (-2, v, -1), (2, u, v)]
    for i, j in combinations(range(3*r), 2):
        terms = R.copy()
        for z in sparse(r):
            for d in (i, j):
                terms.extend([(z, u, d), (z, v, d), (-z, d, -1)])
        for z in sparse(r*r):
            terms.append((z, i, j))
        for z in sparse(r):
            terms.append((-z, i, j))
        for s, a, b in terms:
            yield (i, j), ((a, b, s), (a, -2, -s), (-2, b, -s), (-2, -2, s))


def check(r):
    routes0 = list(routes(r))
    R = 16*len(routes0)
    assert r & (r-1) or 4*len(routes0) == 48*comb(3*r, 2)
    for trial in range(3):
        Y = {e: ((p*19+3) % 11-5 if trial else int(max(e) < r))
             for p, e in enumerate(combinations(range(3*r), 2))}
        if trial == 2:
            Y = dict.fromkeys(Y, 0)
        out = []
        for e, copies in routes0:
            plus = 17+max(Y[e], 0)
            minus = 17+max(-Y[e], 0)
            for a, b, s in copies:
                h, l = (plus, minus) if s > 0 else (minus, plus)
                assert abs(s).bit_count() == 1
                hi = (1 << 40) + h*abs(s)
                assert hi == ((1 << 40) | (h*abs(s)))
                out.append((a, b, hi-l*abs(s)-(1 << 40)))
        assert sum(z for _, _, z in out) == 0
        # Combine repeated endpoint types only for evaluation.
        coeff = {}
        for a, b, z in out:
            coeff[a, b] = coeff.get((a, b), 0)+z
        for bits in product(range(2), repeat=3*r+2):
            x = bits+(0, 1)
            h = sum(bits[-2:])
            expected = sum(t*((h-1)*(h-2)+r*(h-1)*(x[i]+x[j])+r*(r-1)*x[i]*x[j])
                           for (i, j), t in Y.items())
            actual = sum(z*(2-R*(x[a]+x[b])+R*(R-1)*x[a]*x[b])
                         for (a, b), z in coeff.items())
            assert actual == R*(R-1)*expected
    print('old size', r, 'matching edges', 4*len(routes0), 'readings', 3*2**(3*r+2))


if __name__ == '__main__':
    kernel()
    check(3)
    check(4)
