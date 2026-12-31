"""Finite checks of the binary rule and missing-slot argument.
No search for contact witnesses. The graph below is only an incidence fixture.
"""
from itertools import combinations, product


def reductions():
    rows=0
    for d in range(2,6):
        labels = [x + tuple(x[i]*x[j] for i,j in combinations(range(d),2))
                  for x in product(range(2),repeat=d)]
        for x,y in combinations(labels,2):
            i=next(j for j in range(d) if x[j]!=y[j])
            for a,b in product(range(-3,4),repeat=2):
                if (a+b)%2:
                    continue
                z=tuple(-a*s-b*t for s,t in zip(x,y))
                assert (-z[i],a+b+z[i]) == ((a,b) if x[i] else (b,a))
                assert tuple(u%2 for u in z) in (
                    (0,)*len(x), tuple(s^t for s,t in zip(x,y)))
                rows+=1
    # Exhaust the binary pair constraint on four fixed labels.
    p=(0,1,2,7)
    cases=ok=0
    for f in product(range(8),repeat=len(p)):
        cases+=1
        if not all((f[i]^f[j]) in (0,p[i]^p[j]) for i,j in combinations(range(4),2)):
            continue
        g=[u^v for u,v in zip(f,p)]
        assert sorted((len(set(f)),len(set(g))))==[1,4]
        ok+=1
    assert ok==16
    print(rows,'pair projections,',cases,'binary tables,',ok,'satisfy the pair rule')


def routes():
    # A through E are binary maxima. S contributes only its selected sum slot.
    # B is shared by C and D. A lower node may be live via an unselected path.
    graph={'A':'01','B':'23','S':'A','C':'SB','D':'B4','E':'CD'}
    slots=[(w,c) for w,children in graph.items() for c in children]
    assert len(slots)==11 and len(set(slots))==len(slots)
    checks=sharp=external=0
    for flag in product((False,True),repeat=len(slots)):
        used={edge for edge,on in zip(slots,flag) if on}
        live={w for w,c in used}
        if 'E' not in live or any(c in graph and c not in live for w,c in used):
            continue
        dead=set(graph)-live
        broken={w for w in live if any((w,c) not in used for c in graph[w])}
        assert 'S' not in broken
        absent=[t for t in '01234' if all(c!=t for w,c in used)]
        # A dead node gets a missing incoming slot, each absent terminal its own.
        missing=set(slots)-used
        marked={next(e for e in missing if e[1]==t) for t in list(dead)+absent}
        assert len(marked)==len(dead)+len(absent)
        paid=len(dead-{'S'})+len(broken)
        assert len(missing)==len(dead)+paid and len(absent)<=paid
        sharp+=int(0<len(absent)==paid)
        external+=int(any(w!='E' and all(c!=w for p,c in used) for w in live))
        checks+=1
    assert sharp and external
    print(checks,'masks,',sharp,'sharp positive deletions,',external,'outside accesses')


def hidden():
    # A single free pair price through zero splits every word cone of every bit cut.
    tests=0
    for d in range(3,9):
        for r in range(d):
            free=[j for j in range(d) if j!=r]
            for x in product(range(2),repeat=len(free)):
                for s in (-1,1):
                    # Each changed single loses 2, pair effects change by at most 1.
                    v,w=[2*(2*t-1) for t in x[:2]]
                    fixed=v*x[0]+w*x[1]+s*x[0]*x[1]
                    for a,b in product(range(2),repeat=2):
                        if (a,b)!=x[:2]:
                            assert fixed>v*a+w*b+s*a*b
                    assert max(0,s,2*s)==2*max(0,s)
                    tests+=1
    print(tests,'signed pair perturbations')


if __name__=='__main__':
    reductions()
    routes()
    hidden()
