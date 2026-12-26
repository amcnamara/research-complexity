"""Exact checks of the universal prefix test. Run with python3 -B."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement

def sums(p, idx):
    return sum((p[j] for j in idx), F(0))

def harm(n, k):
    return sum((F(1, i) for i in range(k+1, n+1)), F(0))

def exhaustive():
    laws = rows = sizes = 0
    for n in range(1, 9):
        # One orbit for each sorted law on the denominator-10 grid.
        for v in combinations_with_replacement(range(11), n):
            if sum(v) != 10:
                continue
            p = tuple(F(i, 10) for i in reversed(v))
            m = int(1 / p[0])
            laws += 1
            thresholds = []
            for i in range(1, n+1):
                sets = tuple(combinations(range(n), i))
                best = [max(sums(p, s[i-q:]) for s in sets)
                        for q in range(i+1)]
                assert best == [sum(p[i-q:i]) for q in range(i+1)]
                sizes += len(sets)
                thresholds.append(best)
            for t in range(11):
                eps = F(t, 10)
                opt = [F(max(q for q,b in enumerate(best) if b <= eps), i)
                       for i, best in enumerate(thresholds, 1)]
                for k in range(1, m+1):
                    # At d=optimum the sufficient condition must hold at
                    # least weakly in the reverse direction by continuity.
                    d = min(opt[k-1:])
                    assert eps*(d + harm(n,k)) >= d*(1-(1-d)*F(k,m))
                    if not t:
                        assert not d
                    rows += 1
    print('prefix laws, sets, (law, budget, minimum) cases', laws, sizes, rows)

def tail(n, m, k, d):
    q = int(d*k)+1
    a = F(m-k+q,m)
    scale = a/(F(q,k) + harm(n,k))
    p = [F(1,m)]*(k-q) + [scale / max(i,k) for i in range(k-q+1,n+1)]
    assert sum(p) == 1 and max(p) <= F(1,m) and p == sorted(p,reverse=True)
    price = a*(d + F(1,k))/((1-d)*(F(q,k) + harm(n,k)))
    for i in range(k,n+1):
        j = i-int(d*i)-1
        assert j >= k-q and sum(p[j:i]) <= price
    return price

if __name__ == '__main__':
    exhaustive()
    count = 0
    for m in range(1,27):
        for n in (4*m,6*m+1):
            for k in range((m+1)//2, m+1):
                for d in (F(0),F(1,39),F(2,15),F(1,4),F(1,2)):
                    tail(n,m,k,d)
                    count += 1
    print('head and tail controls', count)
