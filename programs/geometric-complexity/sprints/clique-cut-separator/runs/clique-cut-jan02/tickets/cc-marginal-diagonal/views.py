"""Rational checks of the common cut functional and full-support products."""
from fractions import Fraction as F
from itertools import combinations, permutations
from collections import defaultdict
from math import comb, prod


def g(j):
    return (j-1)*(j-2)//2


def interpolation(t):
    nodes = [1, 2]+[32*i*i for i in range(1, t)]
    a = {j: prod(F(v, v-j) for v in nodes if v != j) for j in nodes}
    assert sum(a.values()) == 1
    for d in range(1, t+1):
        assert sum(v*j**d for j, v in a.items()) == 0
    assert abs(a[1]) <= 3 and abs(a[2]) <= 2
    assert all(j*j*abs(a[j]) <= 5 for j in nodes[2:])
    w = {j: (F(256) if j < 3 else abs(a[j])/j) for j in nodes}
    assert sum(a[j]**2/w[j] for j in nodes) <= 1
    reading = sum(w[j]*g(j) for j in nodes)-1
    assert reading <= -F(1, 2) and (1+sum(w.values()))/-reading <= 1028
    return max(nodes)


def powers(k, limit):
    return [frozenset(z) for d in range(limit+1) for z in combinations(range(k), d)]


def rewrite(z, a):
    # Reduce to words of size ≤2, then use two inside positions.
    ans = defaultdict(int)
    empty = frozenset()

    def add(s, n):
        if not s or s & a:
            ans[s] += n
        else:
            ans[empty] += n
            for u, sign in [(frozenset([0]), 1), (frozenset([1]), 1), (frozenset([0, 1]), -1)]:
                ans[u | s] += sign*n
                ans[u] -= sign*n

    add(empty, g(len(z)))
    for i in z:
        add(frozenset([i]), 2-len(z))
    for edge in combinations(z, 2):
        add(frozenset(edge), 1)
    assert ans[empty] == g(len(z & a))
    assert all(not s or (len(s) <= 4 and len(s & a) in (1, 2)) for s in ans)
    return ans


def moments(q, coords):
    return [sum(n for z, n in q.items() if u <= z) for u in coords]


def align():
    k = 9
    a = frozenset(range(3))
    coords = powers(k, 2)
    for z in powers(k, k):
        table = rewrite(z, a)
        assert sum(map(abs, table.values())) <= 21*k*k
        assert moments(table, coords) == moments({z: 1}, coords)
    tight = {z: 2**15*k*k for z in powers(k, 4) if g(len(z & a)) == 0}
    target = moments({**tight, frozenset(): -1}, coords)
    count = 0
    for l, m in combinations(a, 2):
        for f, t in permutations(sorted(set(range(k))-a), 2):
            q = {frozenset([l, t]): 128, frozenset([f, m]): 128,
                 frozenset([l, m]): 256, frozenset([f, t]): -1}
            assert all(len(z & {l, f}) == len(z & {m, t}) == 1 for z in q)
            remain = tight.copy()
            for z, n in q.items():
                for word, v in rewrite(z, a).items():
                    if word:
                        remain[word] -= n*v
            assert min(remain.values()) > 0
            assert [x+y for x, y in zip(moments(remain, coords), moments(q, coords))] == target
            count += 1
    return 1 << k, count


def perturbed(r):
    k, n = 3*r, 2*r
    L, Q = k**20, k**30
    x = [L if i < r else 1 for i in range(k)]
    u = [Q*v+i+1 for i, v in enumerate(x)]
    assert (max(u)**2+31).bit_length() < comb(k, 2)**2
    assert len(set(v*(sum(u)-v) for v in u)) == k
    # After subtracting the constant 1/2, prescribe 0,1,2 outside hits.
    s, c, t = F(L*L)-F(1, 2), F(L)-F(1, 2), F(1, 2)
    w2 = comb(n, 2)*t
    w1 = (r*n*c - 2*(r-2)*w2)/(r-1)
    w0 = s-(comb(r-1, 2)*w1+comb(r-2, 2)*w2)/comb(r, 2)
    assert min(w0, w1, w2) > 0
    for i, goal in enumerate((s, c, t)):
        observed = sum(w*comb(r-j, 2-i)*comb(j, i) for j, w in enumerate([w0, w1, w2]))
        assert observed == goal*comb(r, 2-i)*comb(n, i)
    # Reserve with small perturbations. Verify positivity of all edge coefficients.
    y = {(i, j): 1+2*(F(u[i]*u[j], Q*Q)-x[i]*x[j]) for i, j in combinations(range(k), 2)}
    assert max(v-1 for v in y.values()) <= F(1, 128*k*k)
    mass = sum(y.values())/comb(r, 2)
    a = F(r-2, k-2)
    b = a*F(r-3, k-3)
    h = [sum(v for e, v in y.items() if i in e)/(r-1) for i in range(k)]
    sums = [(v-a*mass)/(1-a) for v in h]
    weights = {(i, j): (v-(a-b)*(sums[i]+sums[j])-b*mass)/(1-2*a+b)
               for (i, j), v in y.items()}
    assert min(weights.values()) > 0 and sum(weights.values()) == mass
    assert all(sum(v for e, v in weights.items() if i in e) == sums[i] for i in range(k))
    # Signed common word score, normalized by the actual mass.
    if r == 3:
        words = {z: 2**15*k*k for z in powers(k, 4) if g(len(z & set(range(r)))) == 0}
        words[frozenset()] = -1
        m = F(sum(u[i]*u[j] for i, j in combinations(range(k), 2)), comb(r, 2))
        p = [F(v*(sum(u)-v), r-1) for v in u]
        total = sum(w*(m-sum(p[i] for i in z)+sum(u[i]*u[j] for i, j in combinations(z, 2)))
                    for z, w in words.items())
        assert total/(m*sum(words.values())) < -F(1, 2**17*k**6)
    return k, len(weights)


if __name__ == "__main__":
    print("degree 1..48, largest node", max(interpolation(i) for i in range(1, 49)))
    print("word identities and aligned slices", align())
    print("full support", [perturbed(r) for r in (3, 5, 9, 19)])
