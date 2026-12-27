"""Exact finite tests of the conditioning argument. Run with python3 -B check.py."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import isqrt


def parity(n):
    return n.bit_count() % 2


def first(u):
    return parity(u & 14) ^ int((u & 3) == 3)


def second(u):
    return first(u) ^ (u & 1)


def third(u):
    return ((u >> 2) & 1) ^ int((u & 11) == 11)


# Three offsets per horizontal direction. For each of the nine base
# points, the mask specifies the windows used by its vertical indicator.
edges = (1, 2, 4, 8, 3, 6, 12, 9, 7)
worlds = tuple(range(16))
offsets = tuple(range(3))
F = tuple(tuple(g(u) for u in worlds) for g in (third, parity, second))
G = tuple(tuple(g(u) for u in worlds) for g in (first, second, third))
V = tuple(tuple(parity(u & e) for u in worlds) for e in edges)


def atomic():
    """Test the binary update on every nonzero law of small integer mass."""
    count = 0
    for a, b, c, d in product(range(7), repeat=4):
        n = a+b+c+d
        if not n:
            continue
        p, u, f = Q(c+d, n), Q(d, n), Q(b+d, n)
        low = Q(b, a+b) if a+b else Q(1)
        high = Q(d, c+d) if c+d else Q(0)
        cov = u-p*f
        assert (1-p)*abs(low-f) + p*abs(high-f) == 2*abs(cov)
        gain = (1-p)*low**2 + p*high**2 - f**2
        assert gain >= 4*cov**2
        count += 1
    print("Binary updates", count)


def low_root(x):
    scale = 10**12
    return Q(isqrt((x.numerator*scale**2)//x.denominator), scale)


def pinning(weights):
    """Two nested experiments with independent stopping indices.

    The finite sampler uses p=4/5 and T=27. These choices test (4)
    through (10) directly, independently of the asymptotic tuning.
    """
    T, m, p = 27, 3, Q(4, 5)
    assert all(sum(bool(e & (1 << j)) for e in edges) <= len(edges)*p**3
               for j in range(4))
    for fn in F+G:
        for j in range(4):
            assert any(fn[u] != fn[u ^ (1 << j)] for u in worlds)
    assert all(w > 0 for w in weights)

    @cache
    def mass(cell):
        return sum(weights[u] for u in cell)

    @cache
    def mean(cell, a):
        return Q(sum(weights[u]*a[u] for u in cell), mass(cell))

    @cache
    def cov(cell, a, b):
        return mean(cell, tuple(x*y for x, y in zip(a, b))) - mean(cell, a)*mean(cell, b)

    @cache
    def split(cell, a):
        return tuple(c for v in (0, 1) if (c := tuple(u for u in cell if a[u] == v)))

    if len(set(weights)) == 1:
        # The first two global bits separately have zero covariance with
        # V[0]. Revealing either one makes the other maximally predictive.
        assert all(cov(worlds, V[0], g) == 0 for g in G[:2])
        assert all(abs(cov(c, V[0], G[1])) == Q(1, 4) for c in split(worlds, G[0]))
        assert all(G[0][u] ^ G[1][u] == V[0][u] for u in worlds)

    # Collapse the full history of independent window samples to the
    # union of exposed indices. Conditional on this union, the history
    # gives no additional information about the word.
    cell_law = Counter()
    for t in range(T):
        prob = 1-(1-p)**t
        for mask in worlds:
            k = mask.bit_count()
            chance = prob**k * (1-prob)**(4-k)
            cells = defaultdict(list)
            for u in worlds:
                cells[u & mask].append(u)
            for values in cells.values():
                c = tuple(values)
                cell_law[c] += chance * mass(c)/(T*mass(worlds))
    assert sum(cell_law.values()) == 1

    @cache
    def children(c, seq):
        if not seq:
            return (c,)
        return tuple(d for parent in children(c, seq[:-1]) for d in split(parent, G[seq[-1]]))

    @cache
    def change(c, var, obs):
        ans = sum(Q(mass(d), mass(c)) * abs(mean(d, var)-mean(c, var))
                  for d in split(c, obs))
        assert ans == 2*abs(cov(c, var, obs))
        return ans

    shifts = Counter()
    horizontal = Counter()
    vertical = Counter()
    histories = violates = 0
    for cell, pr in cell_law.items():
        h_error = Counter()
        v_error = Counter()
        budget = Counter()
        end = Counter()
        for l in range(m+1):
            for seq in product(offsets, repeat=l):
                for c in children(cell, seq):
                    wt = Q(mass(c), mass(cell)*3**l)
                    if l == m:
                        for x in offsets:
                            end[x] += wt*mean(c, F[x])**2
                        continue
                    histories += 1
                    for y, g in enumerate(G):
                        # Record (4) separately for each fixed sequence and next index.
                        shifts[seq, y] += pr * wt * 3**l * sum(
                            change(c, v, g)/2 for v in V)/len(V)
                        for x, f in enumerate(F):
                            n = 3*x+y
                            h_error[n] += wt*abs(cov(c, f, g))/m
                            inc = sum(Q(mass(d), mass(c))*(mean(d, f)-mean(c, f))**2
                                      for d in split(c, g))
                            assert inc >= 4*cov(c, f, g)**2
                            budget[x] += wt*inc/3
                            v_error[n] += wt*abs(mean(c, V[n])-mean(cell, V[n]))/m
        for x in offsets:
            assert budget[x] == end[x]-mean(cell, F[x])**2
            assert 4*m*(sum(h_error[3*x+y] for y in offsets)/3)**2 <= budget[x] <= 1
        for n, v in enumerate(V):
            x, y = divmod(n, 3)
            f, g = F[x], G[y]
            hit = mean(cell, tuple(a*b*c for a, b, c in zip(v, f, g)))
            main = mean(cell, v)*mean(cell, f)*mean(cell, g)
            if hit**2 > main:
                violates += 1
                assert hit <= low_root(main)+low_root(h_error[n])+low_root(v_error[n])
            horizontal[n] += pr*h_error[n]
            vertical[n] += pr*v_error[n]

    assert len(shifts) == 3*(1+3+9)
    assert max(shifts.values())**2 <= Q(4, T)
    # Sum the changes for each prefix before averaging the stopping index.
    total = Q(0)
    for stop in range(m):
        for seq in product(offsets, repeat=stop):
            total += (2*sum(shifts[seq[:j], seq[j]] for j in range(stop)))/Q(m*3**stop)
    assert 0 < sum(vertical.values())/9 <= total
    assert total**2 <= Q(16*m*m, T)
    assert 0 < (sum(horizontal.values())/9)**2 <= Q(1, m)
    assert violates
    print("Window states, prefix histories, triangles, failures without errors",
          len(cell_law), histories, 9*len(cell_law), violates)


def credits():
    count = 0
    for j, a, e in product(range(4), range(3), range(2)):
        # Double the credit and weight.
        w = 4 if (j, a, e) == (3, 2, 0) else 3 if j >= 2 and a else 2*int(j+a > 0)
        assert j+a <= 1+w+2*e
        count += 1
    assert Q(7, 3)-2/Q(857285, 10**6) > Q(38, 10**5)
    assert Q(40017, 10**5)*Q(25421763, 10**10) == Q(1017302689971, 10**15)
    print("Point credits", count)


if __name__ == "__main__":
    atomic()
    pinning((1,)*16)
    pinning(tuple(1+u % 5 for u in worlds))
    credits()
