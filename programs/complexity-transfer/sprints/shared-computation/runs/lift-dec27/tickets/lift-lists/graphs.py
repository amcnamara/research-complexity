"""Finite tests of the Tseitin list thresholds. Pure Python, no graph packages.

An assignment is an integer whose bits label edges. We test fixed small graphs,
enumerating their words and, through four vertices, all label subfamilies.
"""
from collections import defaultdict
from itertools import combinations, product


def components(V, E):
    unseen = set(V)
    parts = []
    while unseen:
        part = {unseen.pop()}
        todo = list(part)
        while todo:
            v = todo.pop()
            for x, y in E:
                if v == y:
                    x, y = y, x
                if v == x and y in unseen:
                    unseen.remove(y)
                    part.add(y)
                    todo.append(y)
        parts.append(part)
    return parts


def bridge_saving(V, E, weight):
    shores = []
    for e in E:
        parts = components(V, set(E)-{e})
        if len(parts) == 2:
            shores.extend(parts)
    return max((min(sum(weight[v] for v in side) for side in (a,b,c))
                for a,b,c in combinations(shores,3)
                if not (a&b or a&c or b&c)), default=0)


def structural(V, E):
    """Compute the four savings directly from deletions, without reading words."""
    E = set(E)
    weight, control = {}, {e:set() for e in E}
    for v in V:
        rem = {e for e in E if v not in e}
        count = len(components(V-{v},rem))
        weight[v] = 1 << (len(E)-len(rem)-count)
        for e in E:
            if v in e or len(components(V-{v},rem-{e})) > count:
                control[e].add(v)

    def w(S):
        return sum(weight[v] for v in S)

    bridges = {e for e in E if len(components(V,E-{e})) == 2}
    regular = E-bridges
    save = bridge_saving(V,E,weight)
    for e,f in product(bridges,regular):
        save = max(save, min(w(part & control[f]) for part in components(V,E-{e}))//2)
    for e,f in combinations(regular,2):
        if len(components(V,E-{e,f})) == 1:
            save = max(save, w(control[e] & control[f])//4)
    for e in regular:
        series = {e} | {f for f in regular-{e} if len(components(V,E-{e,f})) > 1}
        assert all(control[f] == control[e] for f in series)
        parts = components(V,E-series)
        total = w(control[e])
        heavy = max(w(part & control[e]) for part in parts)
        save = max(save,(total-heavy)//2)
    return w(V)-save,w(V)


def critical(records, n):
    """For each singleton output collect its words. Check preservation one bit at a time."""
    unique = defaultdict(set)
    for z, labels in enumerate(records):
        if len(labels) == 1:
            unique[labels[0]].add(z)
    fixed = {}
    for label, words in unique.items():
        fixed[label] = []
        for i in range(n):
            vals = {z >> i & 1 for z in words}
            fixed[label].append(vals.pop() if len(vals) == 1 else None)
    for z, labels in enumerate(records):
        for i in range(n):
            assert any(a in fixed and fixed[a][i] in (None, z >> i & 1)
                       for a in labels)
    return fixed


def prices(fixed, n):
    """Minimum list length forcing each pair, capped at the global price."""
    tau = len(fixed)
    cost = {}
    for i,j in combinations(range(n),2):
        for u,v in product(range(2), repeat=2):
            cost[i,j,u,v] = tau - sum(bits[i] == u and bits[j] == v
                                      for bits in fixed.values())
    return cost


def direct(records, n):
    """Independently inspect every list and all its missed words on tiny examples."""
    N = 1 << n
    all_words = (1 << N)-1
    covered = defaultdict(int)
    for z,labels in enumerate(records):
        for a in labels:
            covered[a] |= 1 << z
    side = [sum(1 << z for z in range(N) if z >> i & 1) for i in range(n)]
    tau = len(covered)
    best = defaultdict(lambda: len(covered))
    misses = [all_words]
    for bits in covered.values():
        misses += [mask & ~bits for mask in misses]
    for chosen, miss in enumerate(misses):
        t = chosen.bit_count()
        if not miss:
            tau = min(tau,t)
            continue
        fixed = [(i,int(bool(miss & mask))) for i,mask in enumerate(side)
                 if not (miss & mask and miss & ~mask)]
        for (i,u),(j,v) in combinations(fixed,2):
            key = i,j,u,v
            best[key] = min(best[key],t)
    return tau, best, len(misses)


def threshold(records, n, small):
    fixed = critical(records, n)
    cost = prices(fixed,n)
    tau = len(fixed)
    tests = 0
    if small:
        direct_tau, direct_cost, tests = direct(records,n)
        assert tau == direct_tau
        assert all(value == min(tau,direct_cost[key]) for key,value in cost.items())
    # At each word record the cheapest equation it violates. An inconsistent
    # graph must exclude every word. A price tau can always use the global list.
    equations = [(i,j,u^v,max(price,cost[i,j,1-u,1-v]))
                 for (i,j,u,v),price in cost.items() if u == 0 and price < tau]
    t2 = max(min((p for i,j,r,p in equations if ((z >> i ^ z >> j) & 1) != r),
                 default=tau) for z in range(1 << n))
    return (t2,tau), fixed, tests


def check(h,E):
    V = set(range(h))
    n = len(E)
    star = [sum(1 << i for i,e in enumerate(E) if v in e) for v in range(h)]
    vertex, clause = [], []
    for z in range(1 << n):
        D = tuple(v for v in range(h) if (z & star[v]).bit_count()%2 != (v == 0))
        assert len(D)%2 == 1
        vertex.append(D)
        clause.append([(v,z & star[v]) for v in D])
    vprice, vf, vt = threshold(vertex,n,h<=4)
    cprice, cf, ct = threshold(clause,n,h<=4)
    assert vprice == (h-bridge_saving(V,E,[1]*h),h)
    assert cprice == structural(V,E)
    for v in V:
        rem = {e for e in E if v not in e}
        c = len(components(V-{v},rem))
        assert sum(u == v for u,_ in cf) == 1 << (star[v].bit_count()-c)
        for i,e in enumerate(E):
            is_bridge = len(components(V,set(E)-{e})) > 1
            assert (vf[v][i] is not None) == is_bridge
            controlled = v in e or len(components(V-{v},rem-{e})) > c
            assert all((bits[i] is not None) == controlled
                       for (u,_),bits in cf.items() if v == u)
    return vprice,cprice,vt+ct


def all_small():
    graphs = words = lists = 0
    for h in range(2,6):
        V = set(range(h))
        pool = list(combinations(range(h),2))
        for size in range(h-1,len(pool)+1):
            for E in combinations(pool,size):
                if len(components(V,E)) == 1:
                    _,_,cases = check(h,E)
                    lists += cases
                    graphs += 1
                    words += 1 << size
    print("connected graphs, edge words, direct lists", graphs, words, lists)


if __name__ == "__main__":
    all_small()
    complete = list(combinations(range(4),2))
    part = complete[1:]
    samples = [
        ("claw",4,[(0,i) for i in range(1,4)],(3,4),(3,4)),
        ("bow tie",5,[(0,1),(1,2),(0,2),(0,3),(3,4),(0,4)],(5,5),(10,12)),
        ("tetrahedron",4,complete,(4,4),(15,16)),
        ("two diamonds",8,part+[(i+4,j+4) for i,j in part]+[(0,4),(1,5)],
         (8,8),(28,32)),
    ]
    for name,h,E,v,c in samples:
        vp,cp,_ = check(h,E)
        print(name,"vertex and clause (binary, global)",vp,cp)
        assert (vp,cp) == (v,c)
    for k in range(3,10):
        E = [(i,(i+1)%k) for i in range(k)]
        vp,cp,_ = check(k,E)
        assert vp == (k,k) and cp == (k+1,2*k)
    print("cycles 3 through 9 passed")
