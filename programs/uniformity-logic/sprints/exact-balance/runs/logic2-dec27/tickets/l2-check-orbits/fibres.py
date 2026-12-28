"""Finite double count for a distinguished next centre.

One isolate, two nonisolated winners, three losers. Two orders share the
inventory. These are probability and symmetry controls, without a ballot.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations

names = tuple(range(6))
group = [(0,*a,*b) for a in permutations((1,2)) for b in permutations((3,4,5))]
edges = [(1,3),(1,4),(1,5),(2,3)]
orders = [{1:2,3:1,4:0,5:0},{1:0,3:0,4:2,5:1}]
# Triangle free, so the radius-one rooted type is just the degree.
inventory = Counter({0:1,1:3,2:1,3:1})
level = 4


def project(e,omit):
    data = [(v,t,ns) for v,t,ns in e if v != omit]
    seen = sorted({t for _,t,_ in data if t>=0})
    return tuple((v,-1 if t<0 else seen.index(t),ns) for v,t,ns in data)


def rename(e,p):
    return tuple(sorted((p[v],t,tuple(sorted(p[u] for u in ns)))
                        for v,t,ns in e))


@cache
def canonical(e,x=-1):
    return min((rename(e,p),p[x] if x>=0 else -1) for p in group)


def observations():
    law = Counter()
    for order,num in zip(orders,[2,3],strict=True):
        for p in group:
            adj = defaultdict(set)
            for u,v in edges:
                adj[u].add(v)
                adj[v].add(u)
            full = rename([(v,order.get(v,-1),adj[v]) for v in names],p)
            for size in range(level+1):
                for keep in combinations(names,size):
                    e = full
                    for v in names:
                        if v not in keep:
                            e = project(e,v)
                    law[e] += Fraction(num,5*len(group))
    return law


def check():
    law = observations()
    mass = {}
    orbit = Counter()
    flagged = Counter()
    records = set()
    for e,w in law.items():
        code = canonical(e)
        assert mass.setdefault(code,w) == w
        orbit[code] += 1
        if len(e) == level:
            continue
        for x in set(names)-{v for v,_,_ in e}:
            flagged[canonical(e,x)] += 1
            records.add((e,x))
    # Enumerate from the children. One side counts named extensions.
    # The second uses only one representative of each child orbit.
    counts = defaultdict(Counter)
    deletion = Counter()
    for f in law:
        code = canonical(f)
        for x,_,ns in f:
            e = project(f,x)
            t = len(ns)
            counts[e,x][code,t] += 1
            if f == code[0]:
                deletion[canonical(e,x),code,t] += 1
    assert set(counts) == records
    tally = Counter()
    totals = defaultdict(Counter)
    for (e,x),row in counts.items():
        flag = canonical(e,x)
        mentioned = {u for _,_,ns in e for u in ns}
        tally["visible" if x in mentioned else "unseen"] += 1
        marginal = Fraction()
        for (orbit_id,t),num in row.items():
            assert num*flagged[flag] == orbit[orbit_id]*deletion[flag,orbit_id,t]
            tally["multiplicities"] += 1
            tally["repeated"] += num > 1
            tally["symmetric deletions"] += deletion[flag,orbit_id,t] > 1
            marginal += num*mass[orbit_id]
            totals[e][t] += num*mass[orbit_id]
        assert marginal == law[e]
    for e,w in law.items():
        if len(e) == level:
            continue
        present = Counter(len(ns) for _,_,ns in e)
        for t,m in inventory.items():
            assert totals[e][t] == (m-present[t])*w
            tally["conditional totals"] += 1
    assert tally["visible"] and tally["unseen"] and tally["repeated"]
    assert tally["symmetric deletions"]
    print("named events, orbits, distinguished orbits",len(law),len(mass),len(flagged))
    print(sorted(tally.items()))


if __name__ == "__main__":
    check()
