"""Test triangular extraction against direct labelled masses on all hosts through order 8."""
from collections import Counter
from itertools import combinations
from math import comb, prod
from records import canonical, components, score


def expanded(poly, other, scalar, out):
    for i,a in poly.items():
        for j,b in other.items():
            out[i+j]+=scalar*a*b


def classes(maximum):
    table={(): ([],1)}
    for i in range(maximum):
        nxt={}
        for g,amount in table.values():
            free=[v for v in range(i) if len(g[v])<3]
            for j in range(4):
                for chosen in combinations(free,j):
                    h=[v.copy() for v in g]+[set(chosen)]
                    for v in chosen:
                        h[v].add(i)
                    key=canonical(h,[list(range(i+1))])
                    nxt[key]=(h,amount+nxt.get(key,(None,0))[1])
        table=nxt
        yield i+1,table.values()


def replay():
    a,b,c,t=[Counter({0:1})],[Counter()],[Counter()],[Counter({0:1})]
    for n,all_g in classes(8):
        a.append(Counter())
        b.append(Counter())
        true_connected=Counter()
        true_total=Counter()
        for g,mass in all_g:
            parts=list(components(range(n),g))
            w=[sum(score(g,v)[0] for v in z) for z in parts]
            true_total[sum(w)]+=mass
            if len(parts)==1:
                true_connected[sum(w)]+=mass
            # Deliberately wrong unanchored rule. Even the exponent may change.
            val=[(len(z)+j)%5-2 for z,j in zip(parts,w)]
            exps=[len(z)-j for z,j in zip(parts,w)]
            a[n][sum(exps)]+=mass*prod(val)
            for i,z in enumerate(parts):
                b[n][w[i]+sum(exps)-exps[i]]+=mass*len(z)*prod(val[:i]+val[i+1:])
        num=b[n].copy()
        for s in range(1,n):
            expanded(c[s],a[n-s],-comb(n,s)*s,num)
        assert all(v%n==0 for v in num.values())
        c.append(Counter({i:v//n for i,v in num.items()}))
        t.append(Counter())
        for s in range(1,n+1):
            expanded(c[s],t[n-s],comb(n-1,s-1),t[n])
        assert c[n]==true_connected and t[n]==true_total
    assert t[8][4]==1246070
    print('orders checked',len(t)-1,'unanchored and recovered middle',a[8][4],t[8][4])


if __name__=='__main__':
    replay()
