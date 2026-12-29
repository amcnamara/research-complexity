"""Check the basis criterion including grouping and one extra dimension."""
from itertools import combinations_with_replacement, product
from collections import Counter
from reduced import span, total, stages, S, Z

out=Counter()


def exhaustive():
    options=list(combinations_with_replacement(range(1,8),2))
    for groups in product(options,repeat=3):
        out['menus']+=1
        if any(len(span(chosen))<8 for chosen in product(*groups)):
            continue
        out['basis']+=1
        # Distinct lifts into a space with one permission bit.
        for signs in (0,21,10,43,37,63):
            lifted=[[2*a+((signs>>(i*2+j))&1) for j,a in enumerate(pair)]
                    for i,pair in enumerate(groups)]
            plain=[[span((x,)) for x in pair] for pair in lifted]
            bulky=[[span(choice) for choice in product(*lifted[:2])],plain[2]]
            for menu in (plain,bulky):
                D=stages(menu)
                assert total(D[-1])==Z and len(D)<=4
                out['lifted systems']+=1
                out['incompatible']+=(1 in total(D[0]))
                out['all three rounds']+=len(D)==4


def extra():
    groups=[(1,2,4),(3,5,7)]
    lifts=[(3,4,8),(6,10,14)]
    for a,b in product(*groups):
        assert len(span([a,b]))==4
        out['independent extra']+=1
    menu=[[span([x]) for x in pair] for pair in lifts]
    D=stages(menu)
    assert len(D)==1 and S<=total(D[0])
    # No quotient to rank two preserves every transversal.
    for kernel in range(1,8):
        assert any(kernel in span(pair) for pair in product(*groups))
        out['failed projections']+=1
    # With four-dimensional lifts, rejoin the two lists at once.
    for a,b in product(*lifts):
        for u,v in product(range(16),repeat=2):
            targets={}
            for i,j,h in product(range(2),repeat=3):
                t=u^v^(i*a)^(j*b)^h
                assert t not in targets
                targets[t]=(i,j,h)
            for t in range(16):
                covered={h for h in S if t^h^u^v in span([a,b])}
                assert covered==({targets[t][2]} if t in targets else set())
                out['exact comparisons']+=1


if __name__=='__main__':
    exhaustive()
    extra()
    print(dict(out))
