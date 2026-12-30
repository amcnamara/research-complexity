"""Exact local checks for (25)-(29), including relabeling and old spans."""
from fractions import Fraction as F
from itertools import combinations, product


def rank(rows):
    basis = {}
    for row in rows:
        x = list(map(F, row))
        for i, v in enumerate(x):
            if not v:
                continue
            if i not in basis:
                basis[i] = [a/v for a in x]
                break
            for j in range(i, len(x)):
                x[j] -= v*basis[i][j]
    return len(basis)


def products():
    trials = 0
    for a, b, z in product([0, F(1, 3), 2, 5], [0, 1, F(3, 7)], map(F, [-1, 0, 1, "-3/5"])):
        if not a+b:
            continue
        am, bm, ap, bp = [(1+s*z)*x/2 for s in [1, -1] for x in [a, b]]
        tm = (1+z)*(a+b)/2
        assert am+2*ap+bp == a+(1-z)*(a+b)/2
        assert bp+am+2*bm == b+tm
        for u, phi in product([-3, -1, 0, 1, 2], [F(1, 3), F(5, 7)]):
            paid = max(u, 0)*(ap+bp)+max(-u, 0)*(phi*(am+bm)+(1-phi)*tm)
            assert paid == (abs(u)-z*u)*(a+b)/2
            trials += 1
    # Homogeneous freedoms in all five entries in order am,bm,ap,bp,tm.
    # Include arbitrary changes to old and other slots as the sixth entry.
    # They have zero coefficient at both probe prices.
    eqs = [[1, 0, 2, 1, 0, 0], [1, 2, 0, 1, 0, 0],
           [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0]]
    good = [1, 0, 0, 0, 0, 0]
    assert rank(eqs) == rank(eqs+[good]) == 4
    assert rank(eqs[1:]) < rank(eqs[1:]+[good])
    return trials


def four_rows(n):
    M = n//2
    L = M//2
    pairs = list(combinations(range(n), 2))
    gamma = F(2*M, n)
    denom = 4*n*(n+1)*(L+1)**2
    steps = [F(h*h, denom) for h in range(L+1)]
    phi = [F(1, 2)] + [F(1, 2)+F(1, 3**h) for h in range(1, L+1)]
    delta = [(2-gamma)*(v-phi[0]) for v in phi[1:]]
    old = [[1]*L, list(range(L))]
    for h in range(L):
        span = old + [[int(i == h) for i in range(L)]]
        assert rank(span+[delta]) == rank(span)+1

    def distance(i, j):
        i, j = i//2, j//2
        if max(i, j) == M:
            return -1
        return min((i-j) % M, (j-i) % M)

    # Construct the actual four translates. Each inverse map acts on labels.
    trials = 0
    sums = set()
    for h, step in enumerate(steps):
        prices = {f: -2 if distance(*f) == 0 else step if distance(*f) == h else 0
                  for f in pairs}
        sums.add(sum(prices.values()))
        assert all((w + gamma < 0) == (distance(*f) == 0) for f, w in prices.items())
        for i, j in combinations(range(M), 2):
            a, b, c, d = 2*i, 2*i+1, 2*j, 2*j+1
            V = {(a, c): 1, (b, d): 1, (a, d): -1, (b, c): -1}
            mixed, good = dict.fromkeys(pairs, 0), dict.fromkeys(pairs, 0)
            for left, right in product([0, 1], repeat=2):
                pre = list(range(n))
                pre[b], pre[c] = c, b
                if left:
                    pre[a], pre[b] = pre[b], pre[a]
                if right:
                    pre[c], pre[d] = pre[d], pre[c]
                sign = (-1)**(left+right)
                for f in pairs:
                    x, y = f
                    w = prices[tuple(sorted((pre[x], pre[y])))]
                    mixed[f] += sign*w
                    good[f] += sign*phi[h]*max(-w-gamma, 0)
            for f in pairs:
                assert mixed[f] == -2*(2+prices[a, c])*V.get(f, 0)
                assert good[f] == 2*phi[h]*(2-gamma)*V.get(f, 0)
            trials += 1
    assert len(sums) == L+1
    return trials


if __name__ == "__main__":
    print("split identities", products())
    for n in (16, 17):
        print("n", n, "four-row comparisons", four_rows(n))
