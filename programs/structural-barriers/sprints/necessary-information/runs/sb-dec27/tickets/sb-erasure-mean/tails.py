"""Exact checks for rank jumps, edge costs, tilted product laws and the asymptotic error."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from counts import rank_law, mean
from patterns import counts_all


def check_rank(limit):
    checks = 0
    for d in range(1, limit+1):
        S = 2**d-1
        for mu in range(limit+1):
            law = rank_law(mu, d)
            d0 = max(1, d-mu)
            assert law[d-d0]*(2**d0-1) >= F(S, 4*2**mu)
            assert sum(p*(2**(d-r)-1)**2 for r, p in enumerate(law)
                       if d-r >= 2) <= F(2*S*(S-1), 2**(2*mu))
        for t in range(1, limit+1):
            for x in range(max(t, d), limit+1):
                for y in range(x, limit+1):
                    joint = sum(v*rank_law(x-t, d-r)[d-r]*rank_law(y-t, d-r)[d-r]
                                for r, v in enumerate(rank_law(t, d)))
                    cov = joint-rank_law(x, d)[d]*rank_law(y, d)[d]
                    assert cov >= F(2**(d+t), 512*2**(x+y))
                    checks += 1
    return checks


def edge_cost(n, d):
    sides, hist = counts_all(n, d)
    checked = 0
    for mask in range(1, len(hist)):
        family = [x for i, x in enumerate(sides) if mask >> i & 1]
        # These are the remaining rows in the quotient. Use all intersections.
        g = [rank_law(len(s), d)[d] for s in family]
        whole = prod(g)
        acc = F(0)
        gains = [F(0)]
        for i, j in combinations(range(len(family)), 2):
            a, b = family[i], family[j]
            if a & b:
                acc += F(1, 2**(len(a)+len(b)))
                u = (1 << sides.index(a)) + (1 << sides.index(b))
                pair = F(hist[u], 2**(n*d))
                gains.append((pair-g[i]*g[j])*whole/(g[i]*g[j]))
        cost = (2**d-1)**2*acc if d >= 2 else 0
        assert F(hist[mask], 2**(n*d)) >= whole+max(gains)-cost
        checked += 1
    return checked


def tilt_checks(p):
    q = [x/(2-x) if j < 2 else x for j, x in enumerate(p)]
    for bits in product((0, 1), repeat=len(p)):
        def prob(params):
            return prod(x if b else 1-x for x, b in zip(params, bits, strict=True))
        assert prob(q)*(1-p[0]/2)*(1-p[1]/2) == prob(p)/2**sum(bits[:2])


def asymptotic(n, k, p):
    S, L, g = 2**k-1, len(p), prod(p)
    eta = min(min(x, 1-x) for x in p)
    assert eta > 0 and L >= 3
    A, B = [], []
    for a, b in combinations(p, 2):
        A.append(1-(a+b-a*b)/2)
        B.append(1-(a+b)/2+(a*b+g)/4)
        assert A[-1]-B[-1] >= eta**3/4
    lead = S*sum(a**n-b**n for a, b in zip(A, B, strict=True))
    error = (comb(L, 2)*S*S*(S-1)+comb(L, 3)*S**3)*(max(A)-eta**3/2)**n
    return lead, error


if __name__ == "__main__":
    print("rank jump covariance tests", check_rank(12))
    print("edge tests", edge_cost(3, 1), edge_cost(4, 2))
    for p in [(F(1, 2),)*3, (F(1, 3), F(1, 2), F(2, 3), F(1, 2))]:
        tilt_checks(p)
        for n in range(1, 5):
            for k in range(1, min(3, n)+1):
                T, R = mean(n, k, p)
                a, b = asymptotic(n, k, p)
                assert abs(T-R-a) <= b
    print("two tilt checks and eighteen small exact comparisons passed")
    p = [F(2, 5), F(1, 2), F(1, 2), F(1, 2), F(3, 5)]
    lead, error = asymptotic(300, 4, p)
    assert 0 < error < lead
    print("N=300 K=4", tuple(map(str, p)), "lead", float(lead), "error", float(error))
