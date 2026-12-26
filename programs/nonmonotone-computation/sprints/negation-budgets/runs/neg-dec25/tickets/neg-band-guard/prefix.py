"""Check (16)--(18) even for arbitrary replies to the singleton queries."""
from itertools import product


def direct(w, x, D, P, a):
    costs = []
    for z in range(1 << len(w)):
        if z & ~x or z.bit_count() < a or z | D != (1 << len(w))-1:
            continue
        price = sum(k for i,k in enumerate(w) if z >> i & 1)
        risk = max((k for i,k in enumerate(w) if not (z | P) >> i & 1), default=0)
        costs.append(price + risk)
    return min(costs, default=None)


def using_prefixes(w, x, D, P, a):
    if x.bit_count() < a:
        return None
    n = len(w)
    full = (1 << n)-1
    total = sum(w)
    costs = []
    for r in set(w) | {0}:
        omit = D & (P | sum(1 << i for i,k in enumerate(w) if k <= r))
        if x | omit != full:
            continue
        saving = 0
        for j in range(1,n+1):
            pref = (1 << j)-1
            permissions = (pref & omit).bit_count()
            suffix = (x & ~pref).bit_count()
            wires = sum(permissions >= u and suffix >= a-j+u for u in range(1,j+1))
            saving += wires * (w[j-1] - (w[j] if j < n else 0))
        costs.append(total - saving + r)
    return min(costs, default=None)


def compare():
    for w in [(1,1,1,1,1), (15,8,6,3,1), (7,7,2,0,0), (2**67,2**59,4,2,1)]:
        counts = [0,0]
        for (x,D,P), a in product(product(range(1 << len(w)), repeat=3),range(len(w)+1)):
            want = direct(w,x,D,P,a)
            got = using_prefixes(w,x,D,P,a)
            assert want == got, (w,x,D,P,a,want,got)
            counts[want is not None] += 1
        print("weights", w, "infeasible / feasible", counts)


if __name__ == "__main__":
    compare()
