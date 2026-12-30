"""Finite exact tests of stack.md. Price rows on four singles only.
The four displayed singles determine the support values by their signs.
All coordinates, including every pair, are retained in the columns.
"""
from collections import Counter
from itertools import combinations
from math import comb

h, k, i, j = range(4)
M = 2


def family(case, s):
    if case == 'full':
        return list(combinations(range(2*s), s))
    shared = (h, k) + tuple(range(4, s+1))
    alt = j if case == 'equal' else s+1
    return [shared+(alt,), shared+(i,)]


def example(case, s):
    splits = family(case, s)
    n = 2*s
    K, C = 2**(s-1), 2**s
    coords = [(u,u) for u in range(n)] + list(combinations(range(n), 2))
    def code(b, index):
        ordered = sorted(b, key=lambda u: (u != h, u == k, u))
        if case == 'unequal' and not index:
            ordered[-2], ordered[-1] = ordered[-1], ordered[-2]
        return {u: 2**l for l,u in enumerate(ordered)}
    tags = [code(b,m) for m,b in enumerate(splits)]
    useful = [m for m,b in enumerate(splits) if h in b and k in b]
    ell = comb(n-3,s-2) if case == 'full' else 1
    marked_i = [m for m in useful if i not in splits[m]][:ell]
    marked_j = [m for m in reversed(useful) if j not in splits[m]][:ell]
    assert len(marked_i) == len(marked_j) == ell
    m_ij = sum(i not in splits[m] and j not in splits[m] for m in useful)
    price = {i:1, j:1, k:-M*K, h:2*M + (M*M*K if case == 'full' else 0)}
    # Zero target word, maximizing h in every negative block.
    def endpoint(marks, raised):
        total, room = Counter(), Counter()
        marks = set(marks)
        for r, d in enumerate(tags):
            plus, minus = set(d), set()
            if h in d:
                minus.add(h)
                if r not in marks:
                    plus.discard(k)
            L = M*(2*C + sum(d[u] for u in plus)-sum(d[u] for u in minus))
            assert 0 < L <= 12*K
            if h not in d:
                assert L == M*(2*C+sum(d.values()))
            else:
                assert h in plus and h in minus
            for c in coords:
                u, v = c
                if u in d and v in d:
                    total[c] += (u in plus and v in plus) + (u in minus and v in minus)
                elif c == (h,h) or c == (raised,raised):
                    total[c] += L
                elif c == (k,k):
                    total[c] -= L
                else:
                    room[c] += L
        # Every adjustable pair involving k has only the marked-count
        # contribution in addition to the reference total.
        for u in range(2, n):
            if room[k,u]:
                need = sum(u in splits[r] for r in marks)
                assert need <= room[k,u]
                total[k,u] -= need
        return tuple(total[c] for c in coords)
    S = endpoint(marked_i, None)
    A = endpoint(marked_i, i)
    B = endpoint(marked_j, j)
    da, db = A[i]-S[i], B[j]-S[j]
    assert da > 0 and db > 0
    for u in range(len(S)):
        assert A[u]-S[u] == da*(u == i)
        assert B[u]-S[u] == db*(u == j)
    # Direct support at this row by expanding the two independent
    # unary scores in every copy, with no use of the deficit bounds.
    support = sum(max(0,x) for x in price.values())
    for d in tags:
        scale = M*sum(abs(v) for u,v in price.items() if u not in d)
        support += 2*C*scale + sum(max(0, price.get(u,0)+sign*scale*c)
                                   for u,c in d.items() for sign in (-1,1))
    slack = support-sum(p*S[u] for u,p in price.items())
    actual = da+db-slack
    gap = M*K*(ell-m_ij)-(2+sum((i in b)+(j in b) for b in splits))-price[h]
    if case == 'unequal':
        gap = K-7
    assert 0 < gap <= actual <= min(da,db)
    assert slack >= max(da,db)
    print(case, n, len(tags), da, db, gap, actual)


def limits():
    for n in range(14, 401):
        s = n//2
        K, T = 2**(s-1), comb(n,s)
        gain = M*K*comb(n-4,s-3) - 2 - 2*comb(n-1,s-1) - (2*M+M*M*K)
        assert gain*20 >= K*T
    print("balanced arithmetic checks", 401-14)


if __name__ == "__main__":
    for case in ("equal","unequal"):
        for s in (4,5,6):
            example(case,s)
    example("full",7)
    limits()
