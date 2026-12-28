"""Overestimates for three senders in the all-Q calculation."""

from itertools import product
from collections import Counter

IJ = ((0, 1), (0, 2), (1, 2))


def layers_at_three(b):
    # Swap siblings to fix the first chosen child at each parent.
    for choices in product((0,1), repeat=3*b):
        selected = {}
        for i in range(3):
            a, c = sorted({0,1,2}-{i})
            selected[i,a] = [2*x for x in range(b)]
            selected[i,c] = [2*x+choices[b*i+x] for x in range(b)]
        for swaps in product(range(b), repeat=3):
            adj = {(i,x): set() for i in range(3) for x in range(2*b)}
            for (i,j),s in zip(IJ,swaps):
                for v in range(b):
                    x,y = (i,selected[i,j][v]), (j,selected[j,i][(v+s)%b])
                    adj[x].add(y)
                    adj[y].add(x)
            if any(len(adj[x]) == len(adj[y]) == 2 for x in adj for y in adj[x]):
                continue
            yield adj


def options(adj,b):
    # A degree-two terminal must be isolated in the lateral graph.
    zero = [{x for x in adj if x[0]==i and not adj[x]} for i in range(3)]
    for lost in product(*[(0,2) if len(z)==2 else (0,) for z in zero]):
        capacity = [b-x//2 for x in lost]
        for shared in product(range(b+1),repeat=3):
            pairs = dict(zip(IJ,shared))
            used = [sum(v for ij,v in pairs.items() if i in ij) for i in range(3)]
            if any(a>c for a,c in zip(used,capacity)) or used==capacity:
                continue
            arms = [set() for i in range(3)]
            for i in range(3):
                for y,lat in adj.items():
                    j=y[0]
                    if i==j or any(z[0]==i for z in lat):
                        continue
                    q=pairs[tuple(sorted((i,j)))]
                    if not q: continue
                    if not lat and (lost[j] or q>=2): arms[i].add((j,None))
                    for z in lat:
                        if len(adj[z])==2:
                            arms[i].add((j,z))
            for pick in product(*([None]+sorted(a,key=repr) for a in arms)):
                if any(pick[i] is not None and pick[j] is not None and
                       pick[i][0]==j and pick[j][0]==i and
                       pick[i][1] is not None and pick[i][1]==pick[j][1] and
                       pairs[i,j]==1 for i,j in IJ):
                    continue
                yield sum(x is not None for x in pick)


def replay():
    from packing import thirds, fourths
    from profiles import layers, profile, valid
    from regions import pad
    from pieces import controls

    def check(h):
        assert valid(h)
        marks = {x for x in range(len(h)) if profile(h,x)=="Q-GS"}
        targets = Counter()
        low = {x for x in range(len(h)) if x not in marks and len(h[x] & marks) <= 1}
        for x in marks:
            a, _, c, d = layers(h,x)
            y = max((v for v in d if h[v] <= c), key=lambda v: len(h[v]))
            arms = {u for u in a if y in layers(h,u)[2]}
            assert len(arms)==len(h[y]) and not arms & marks
            targets.update(arms)
            if len(h[y])==2:
                assert low & set().union(*layers(h,x)[1:])
        assert max(targets.values(),default=0) <= 2
        return len(marks)

    assert check(controls()[-1]) == 4
    number = 0
    for g in thirds():
        if max(len(g[x]) for x in range(10,22)) != 2:
            continue
        for h in fourths(g):
            filled = pad(h,[x for x in range(22,len(h)) for _ in range(3-len(h[x]))])
            assert check(filled) >= 1
            number += 1
    assert number == 1848
    print("filled presentations",number)


if __name__ == "__main__":
    for b in (1,2):
        layers = list(layers_at_three(b))
        rows = Counter(r for g in layers for r in options(g,b))
        print("parents",b,"layers",len(layers),"senders",sorted(rows.items()))
        assert max(rows) <= 2
        assert (len(layers),rows) == ((4,{0:16,1:6}) if b==1 else
                                     (136,{0:1528,1:2592,2:1176}))
    replay()
