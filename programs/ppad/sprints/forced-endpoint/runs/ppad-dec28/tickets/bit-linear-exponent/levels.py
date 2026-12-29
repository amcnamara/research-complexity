"""Finite checks of actual catalog jumps, modulo weights and degree accounting."""
from collections import Counter
from itertools import combinations, product


def scales(h, tau, g, rem):
    # Base-two exponents, with ell = tau*g + rem.
    ell = tau*g + rem
    upper = ell - 6*g
    sizes = list(reversed(range(upper, 8*g-1, -8*g))) + [upper]*(h-1)
    assert 8*g <= sizes[0] < 16*g and len(sizes) <= tau + h
    assert len(sizes) < 2**(6*g)
    return [0] + [v+g for v in sizes] + [ell]


def paths():
    arrows = list(combinations(range(6), 2))
    n = jumps = 0
    for h in range(3, 7):
        g = 8
        s = scales(h, 80*h, g, 1)
        top = len(s)-1
        allowed = {i: {j for j in range(1, i) if s[i]-s[j] <= 8*g}
                   for i in range(2, top+1)}
        assert all(i-1 in a for i, a in allowed.items())
        for r in range(1, h+1):
            for edges in combinations(arrows, r):
                depth = [0]*6
                for x, y in edges:
                    depth[y] = max(depth[y], depth[x]+1)
                for x, y in edges:
                    i, j = top-depth[x], top-depth[y]
                    assert j in allowed[i] and s[i]-s[j] in (0, 5*g)
                    jumps += depth[y] > depth[x]+1
                n += 1
        # Use two different slots at the same root for the path and its chord.
        assert (top-1, top-h+1, top-1) in product(allowed[top], repeat=3)
        assert top-h in allowed[top]
        assert top-h < top-1 and top-h not in {top-1}
    return n, jumps


def ways(N, count, idx):
    return N//count + int(idx < N % count)


def menus():
    # Small legal menus. Other asymptotic parameter conditions are not assumed.
    m = 64
    cats = [tuple(frozenset((2*i+j, 2*i+j+1)) for i in range(size))
            for j, size in enumerate((12, 13, 14))]
    triples = list(product(range(3), repeat=3))
    tested = 0
    for idx, cs in enumerate(triples):
        assert ways(m, len(triples), idx)*2*len(triples) >= m
        options = [cats[i] for i in cs]
        menu = [row for row in product(*options) if len(set.union(set(), *row)) == 6]
        assert menu and len(menu) <= m**4
        for t in range(1, 4):
            for subset in combinations(range(3), t):
                counts = Counter()
                for j, row in enumerate(menu):
                    counts[tuple(row[i] for i in subset)] += ways(m**4, len(menu), j)
                all_assignments = list(product(*(options[i] for i in subset)))
                for fixed in all_assignments:
                    if len(set.union(set(), *fixed)) == 2*t:
                        value = counts[fixed] * len(all_assignments)
                        assert m**4 <= 16*value and value <= 16*m**4
                        tested += 1
                    else:
                        assert counts[fixed] == 0
    return tested


def budget():
    count = 0
    for h, a, d, w, g in product((3, 4, 8, 16, 33), (0, 1, 5),
                                  (2, 3, 8), (1, 2, 5), (32, 97)):
        tau = 4*d*(1100*h+3*(h-1)+10)
        P = 2*tau*(a+20)
        for rem in (0, tau-d):
            s = scales(h, tau, g, rem)
            ell = s[-1]
            L = (4+a*ell)*(1 if w == 1 else 2**w)
            B = w*L
            R = g//2
            K = 8*tau*(a*(1+2**(w+1)*w)+2)
            Z = B//(R-w+1)
            G = max(Z+2*K, 10*P)
            assert R-w+1 >= g/4 and Z <= 8*tau*w*2**w*(4+a)
            assert K > 3*tau*(a*(1+2**(w+1)*w)+1)
            assert 2*h*((P+h-1)//h) <= G
            for j in range(1, h+2):
                slots = j*2*((P+j-1)//j)
                assert 2*P <= slots < 2*P+2*j
                assert 3*h+slots <= 10*P
            assert 20*P + 5*G + 2*(100*P+12+a*(1+w*2**w)) < (
                10**8*d*(a+20)*(w+1)*2**w*h)
            for i in (1, 2, K//2, K):
                assert R*i+1-w >= (R-w+1)*i
            count += 1
    return count


if __name__ == '__main__':
    print("ordered acyclic tests and skipped levels", paths())
    print("menu prescriptions", menus())
    print("budget cases", budget())
