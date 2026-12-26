"""Check truncation against explicit proofs and the sensitivity restriction step."""
from functools import lru_cache
from itertools import product, combinations
from math import comb
from random import Random

def check_graph(n, gates):
    # Use a bit mask for the set of accepting inputs on a complete cube.
    universe = range(1<<n)
    all_ones = (1<<len(universe))-1
    table = [sum(1<<x for x in universe if ((x>>i)&1)==bit)
             for i in range(n) for bit in (0,1)] + [0,all_ones]
    base = len(table)
    ops = {}
    for op,u,v in gates:
        i=len(table)
        assert u<i and v<i
        ops[i] = op,u,v
        table.append(table[u] & table[v] if op else table[u] | table[v])
    root=len(table)-1

    @lru_cache(None)
    def cut(i,previous,d):
        if i<base or table[i] in (0,all_ones):
            return table[i]
        op,u,v = ops[i]
        d -= int(op!=previous)
        if d<0:
            return 0
        left,right = cut(u,op,d),cut(v,op,d)
        return left&right if op else left|right

    def paths(i,x,choose):
        # Gate reuse forces a single OR decision in each full proof.
        assert (table[i]>>x)&1
        if table[i]==all_ones:
            return []
        if i<base:
            return [()]
        op,u,v=ops[i]
        if op:
            work=paths(u,x,choose)+paths(v,x,choose)
        else:
            work=paths(v if choose[i] else u,x,choose)
        return [(op,)+path for path in work]

    few = {}
    active = constants = 0
    for x in universe:
        if not ((table[root]>>x)&1):
            continue
        choices = {i:[j for j,v in enumerate((u,w)) if (table[v]>>x)&1]
                   for i,(op,u,w) in ops.items() if not op and (table[i]>>x)&1}
        for answers in product(*choices.values()):
            leaves=paths(root,x,dict(zip(choices,answers)))
            blocks=max((sum(a!=b for a,b in zip((None,)+path,path))
                        for path in leaves), default=0)
            few[x]=min(few.get(x,blocks),blocks)
            active+=1
            constants+=int(not leaves)
    for d in range(len(gates)+1):
        actual=cut(root,None,d)
        assert actual & ~table[root] == 0
        expected=sum(1<<x for x in few if few[x]<=d)
        assert actual==expected
    return active,constants,int(any(i>1 for i in few.values()))

def graphs():
    rng = Random(1607)
    count = proofs = pruned = long = shared = 0
    for n in (2,3,4):
        start=2*n+2
        gate_lists=[[(1,0,2),(1,1,3),(0,start,start+1)],
                    [(0,0,1),(1,2,start),(0,start+1,3)],
                    [(0,0,2),(1,start,1),(1,start,3),(0,start+1,start+2)]]
        for _ in range(240):
            rows=[]
            for i in range(start,start+7):
                u = i-1 if i>start and rng.randrange(2) else rng.randrange(i)
                rows.append((rng.randrange(2),u,rng.randrange(i)))
            gate_lists.append(rows)
        for rows in gate_lists:
            hits,zero,deep=check_graph(n,rows)
            refs=[e for _,u,v in rows for e in (u,v) if e>=start]
            shared+=int(len(set(refs))<len(refs))
            proofs+=hits
            pruned+=zero
            long+=deep
            count+=1
    print("DAGs, shared, proof choices, constant, multi-block",count,shared,proofs,pruned,long)

def restriction():
    # For arbitrary small truth tables, average over a fair x and a fair mask.
    tests = tables = 0
    for n in (1,2,3):
        for fn in range(1<<(1<<n)):
            @lru_cache(None)
            def tree(words):
                if len({(fn>>x)&1 for x in words})==1:
                    return 0
                splits=[]
                for i in range(n):
                    a=tuple(x for x in words if x&(1<<i))
                    b=tuple(x for x in words if not x&(1<<i))
                    if a and b:
                        splits.append(1+max(tree(a),tree(b)))
                return min(splits)
            depths=[]
            sens=[]
            for x in range(1<<n):
                pivots = [i for i in range(n) if ((fn>>x)^(fn>>(x^(1<<i))))&1]
                sens.append(len(pivots))
                for free in range(1<<n):
                    words=tuple(y for y in range(1<<n) if (y^x)&~free==0)
                    d=tree(words)
                    assert d>=sum(bool(free&(1<<i)) for i in pivots)
                    depths.append(d)
            for s in range(1,n+1):
                for t in range(1,s+1):
                    bin_tail=sum(comb(s,i) for i in range(t,s+1))
                    assert (sum(x>=s for x in sens)*bin_tail*(1<<n)
                            <=sum(x>=t for x in depths)*(1<<s))
                    tests+=1
            tables+=1
    print("truth tables and tail comparisons",tables,tests)

if __name__=="__main__":
    graphs()
    restriction()
