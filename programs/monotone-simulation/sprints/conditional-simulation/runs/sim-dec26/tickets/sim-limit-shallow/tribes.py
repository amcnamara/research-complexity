"""Exact finite checks of matching formulas. Python 3.10 or later."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, perm


def marked(v, m, r):
    """Distinguished slot free, own block possible, no other forced block."""
    ans = Q(0)
    for j in range(m):
        u = r*(j+1)
        for i in range(j*r+1):  # mixed pairs in the j forced blocks
            d0 = 2+i
            for k in range(2*(r-1)+1):  # D vertices in own other slots
                d = d0+k
                ways = comb(j*r, i) * 2**i * comb(2*(r-1), k)
                prob = Q(ways*perm(v, d)*perm(v, 2*u-d), perm(3*v, 2*u))
                ans += (-1)**j * comb(m-1, j) * prob
    return ans


def actual(v, m, r):
    universe = set(range(3*v))
    total = cases = 0
    for high in combinations(universe, v):
        for live in combinations(universe-set(high), v):
            pool = set(high) | set(live)
            slots = []
            for i in range(m*r):
                edge = {2*i, 2*i+1}
                slots.append(0 if not edge <= pool else 2 if edge <= set(live) else 1)
            terms = [slots[i:i+r] for i in range(0, m*r, r)]
            if not any(all(x == 1 for x in term) for term in terms):
                total += sum(term.count(2) for term in terms if 0 not in term)
            cases += 1
    return Q(total, cases), cases


def score_test():
    # V = 9, pool = 6, and three separate data edges.
    edges = list(combinations(range(9), 2))
    background = {e for e in edges if e[0] < 3 and e[1] < 6}
    data = list(combinations(range(3, 6), 2))
    r, m = 2, 2
    disjoint = frozenset(comb_edges for comb_edges in combinations(edges, 2)
                         if len(set(sum(comb_edges, ()))) == 4)
    pairs = [(a, b) for a in disjoint for b in disjoint
             if len(set(sum(a+b, ()))) == 8]
    rho = Q(2*len(disjoint), len(edges)**2)
    graphs = matches = 0
    for mask in range(8):
        x = background | {e for i, e in enumerate(data) if mask >> i & 1}
        one = sum(set(t) <= x for t in disjoint)
        two = sum(set(a+b) <= x for a, b in pairs)
        g = cnt = 0
        for a, b in pairs:
            k = int(set(a) <= x)+int(set(b) <= x)
            g += int(k > 0)
            cnt += int(k > 0)+max(0, k-1)
            matches += 1
        assert Q(g, len(pairs)) == 2*Q(one, len(disjoint))-Q(two, len(pairs))
        joint = Q(sum(a in x and b in x and len(set(a+b)) < 4
                      for a, b in product(edges, repeat=2)), len(edges)**2)
        assert Q(cnt, len(pairs))+m/rho*joint == m/rho*Q(len(x), len(edges))**r
        graphs += 1
    return graphs, matches


if __name__ == "__main__":
    tests = assignments = 0
    for v in range(2, 5):
        for r in range(1, (3*v)//2+1):
            for m in range(1, (3*v)//(2*r)+1):
                observed, cases = actual(v, m, r)
                assert observed == m*r*marked(v, m, r)
                assert cases == factorial(3*v)//factorial(v)**3
                assignments += cases
                tests += 1
    print("parameters and labelled partitions", tests, assignments)
    print("data graphs and ordered block pairs", *score_test())
