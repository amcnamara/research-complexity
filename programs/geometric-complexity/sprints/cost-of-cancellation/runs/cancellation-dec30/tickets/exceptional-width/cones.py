"""Finite checks for the full normal cones. Pure integer comparisons."""
from itertools import combinations, permutations, product
from math import comb, factorial, gcd
from grid import dot


def rank(rows):
    base = {}
    for row in rows:
        while any(row):
            k = next(i for i, v in enumerate(row) if v)
            if k not in base:
                base[k] = row
                break
            other = base[k]
            row = [other[k]*a - row[k]*b for a, b in zip(row, other)]
            g = gcd(*row)
            if g:
                row = [a//g for a in row]
    return len(base)


def profiles(t, m, edges):
    P = m*m+1
    n = t+m
    for S in combinations(range(n), t):
        payload = sorted(set(range(n))-set(S))
        SS = {n+j for j, (a, b) in enumerate(edges) if a in S and b in S}
        for orders in product(permutations(payload), repeat=t):
            at = dict(zip(S, orders))
            w = [P if a in S else 1 for a in range(n)]
            for i, j in edges:
                if i in S and j in S:
                    w.append(-2*P)
                elif i not in S and j not in S:
                    w.append(2)
                else:
                    a, b = (i, j) if i in S else (j, i)
                    w.append(-2*at[a].index(b)-1)
            yield tuple(w), SS


def check(t, m):
    n, P = t+m, m*m+1
    E = list(combinations(range(n), 2))
    D = n+len(E)
    R = t*P+m
    lo = -2*P-1
    hi = lo + 2**((P+1-lo).bit_length()) - 1
    assert hi >= P+1
    W = list(profiles(t, m, E))
    assert len(set(w for w, _ in W)) == comb(n, t)*factorial(m)**t
    N = dot(W[0][0], W[0][0])
    words = [list(x)+[x[i]*x[j] for i, j in E] for x in product([0, 1], repeat=n)]
    count = hits = 0
    for w, SS in W:
        assert all(v >= -2*P for v in w)
        assert dot(w, w) == N
        assert sum(w[:n]) == R
        # Each subset chooses which selector-pair penalties are strict.
        for b in range(len(SS)+1):
            for drop in combinations(sorted(SS), b):
                price = [a-(3 if i in drop else 0) for i, a in enumerate(w)]
                rows = []
                for i, p in enumerate(price):
                    values = [(2*k*p-k*(k+1), k) for k in range(lo, hi+1)]
                    win = max(values)[0]
                    tight = [k for val, k in values if val == win]
                    if i in drop:
                        assert tight == [lo]
                    else:
                        assert tight == [p-1, p]
                        rows.append([R*(i == j)-p*(j < n) for j in range(D)])
                assert rank(rows) == D-1-b
                hits += 1
        # At scale zero all penalty directions preserve the chosen maxima.
        assert all(not x[i] for x in words if dot(w, x) == P for i in SS)
    # Every generator column against one profile and all cone boundary types.
    # Permuting labels takes care of the remaining choices of split.
    for w, SS in W[:factorial(m)**t]:
        for v, _ in W:
            assert dot(w, v) <= N and (dot(w, v) == N) == (w == v)
            for x in words:
                base = P+4*N-dot(w, [a+4*b for a, b in zip(x, v)])
                assert base == P-dot(v, x)+sum(2*(a-b)**2-c*(a-b)
                                             for a, b, c in zip(w, v, x))
                assert base >= 0 and (base == 0) == (w == v and dot(w, x) == P)
                for i in SS:
                    gap = x[i]+4*(v[i]+2*P)
                    assert gap >= 0 and (base > 0 or gap == 0)
                count += 1
    # Unit rows in both directions and D+1 affinely spanning corners.
    corners = [[1-2*(i == j) for j in range(D)] for i in range(D+1)]
    assert rank([[1-sign*z[i] for z in corners] for i in range(D)
                 for sign in (-1, 1)]) == D+1
    print("t,m", t, m, "profiles", len(W), "face ranks", hits,
          "column checks", count, "box rank", D+1)


if __name__ == "__main__":
    for t, m in [(2, 2), (3, 2), (2, 3)]:
        check(t, m)
