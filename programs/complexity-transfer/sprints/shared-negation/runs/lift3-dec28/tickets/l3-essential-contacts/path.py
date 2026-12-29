"""Small structural checks of the path and its covering sets."""
from collections import Counter
from itertools import combinations, product

stats = Counter()


def add(g,u,v):
    assert u != v and v not in g.get(u,set())
    g.setdefault(u,set()).add(v)
    g.setdefault(v,set()).add(u)


def tree(g,key,leaves):
    # A rooted full binary tree. The root can be used as a
    # half-link. For a cell suppress its root at the end.
    prev = leaves[0]
    for j,x in enumerate(leaves[1:]):
        now = ('branch',key,j)
        add(g,now,prev)
        add(g,now,x)
        prev = now
    return prev


def connected_without(g,v):
    root = next(x for x in g if x != v)
    seen, stack = {v,root}, [root]
    while stack:
        a = stack.pop()
        for b in g[a]-seen:
            seen.add(b)
            stack.append(b)
    return len(seen)==len(g)


def certify(g):
    assert min(map(len,g.values()))>=2 and max(map(len,g.values()))>=3
    assert all(connected_without(g,v) for v in g)
    stats['single deletions'] += len(g)
    # A potential firing would require returning to the
    # same branching vertex through degree-two vertices.
    for v in g:
        if len(g[v])>=3:
            for a in g[v]:
                b,c = v,a
                while len(g[c])==2:
                    b,c=c,next(x for x in g[c] if x!=b)
                assert c!=v
                stats['suppressed walks'] += 1


def owners():
    for q in (2,3):
        for mask in range(8):
            g, rows = {}, []
            for i in range(4):
                rows.append([(i,a,b,c) for a,b in product(range(q),repeat=2)
                             for c in range(q if mask>>i&1 else 1)])
            for i in range(4):
                for u in range(q):
                    leaves = ([r for r in rows[i] if r[2]==u] +
                              [r for r in rows[(i+1)%4] if r[1]==u])
                    root=tree(g,('cell',i,u),leaves)
                    a,b = g.pop(root)
                    g[a].remove(root)
                    g[b].remove(root)
                    add(g,a,b)
                    if mask>>i&1:
                        tree(g,('link',i,u),[r for r in rows[i] if r[3]==u])
            tree(g,'unit',rows[3])
            certify(g)
            stats['owners'] += 1
    for m,extra in product(range(6,16),range(5)):
        n=2*m+extra
        for i in range(1,m-2):
            g={}
            for j in range(n):
                k=(j+1)%n
                if not {j,k}&{i,i+1}:
                    add(g,j,k)
            for j in range(m):
                if j not in (i,i+1):
                    add(g,j,j+m)
            certify(g)
            stats['detours'] += 1


def masks(n):
    # Buffer 0 is the first demand. 1..n are other buffers.
    # Each link bit may be replaced by two requests in series.
    # Each probe compares that buffer to the second demand.
    for on,probe in product(range(1<<n),repeat=2):
        choices = []
        flows = []
        for x in range(1<<(n+1)):
            if ((x ^ (x>>1)) & on):
                continue
            for h in (0,1):
                if (((x>>1) ^ -h) & probe) != probe:
                    continue
                choices.append((x,h))
        # Every component bit and the second terminal are supported.
        assert all({x>>i&1 for x,h in choices}=={0,1} for i in range(n+1))
        assert {h for x,h in choices}=={0,1}
        feasible = any(x&1==0 and not h for x,h in choices)
        # Selected probe equations give odd total. Their prefix
        # paths uniquely fix all necessary link coefficients.
        for p in range(1<<n):
            if p & ~probe or p.bit_count()%2==0:
                continue
            r=0
            for j in range(n):
                if p>>j&1:
                    r ^= (1<<(j+1))-1
            if not r & ~on:
                flows.append((p,r))
                for x,h in choices:
                    assert (h^(x&1))==1
        assert feasible == (not flows)
        stats['assignments'] += len(choices)
        stats['patterns'] += 1
        if not feasible:
            stats['negative patterns'] += 1
        if probe and not (probe & (probe-1)) and flows:
            p,r=flows[0]
            assert r==2*p-1
            for j in range(n):
                if r>>j&1:
                    x=((1<<(n+1))-1)^((1<<(j+1))-1)
                    assert not ((x^(x>>1)) & (on ^ (1<<j)))
                    assert x&1==0 and x>>1 & p
                    stats['essential request positions'] += 2
    old=set()
    for j in range(1,n+1):
        current={p for p in range(1<<j) if p.bit_count()%2}
        assert old < current
        assert 1<<(j-1) in current-old
        old=current
        stats['strict coverage growth'] += 1


def local_minima():
    # For a port depending on at most two status bits, among
    # all completions retain the maximally activated remote ones.
    for n in range(2,8):
        full=(1<<n)-1
        universe=set(range(n))
        for i,j in combinations(universe,2):
            focus=1<<i | 1<<j
            for mask in range(1<<n):
                z=mask | (full^focus)
                assert (z&focus)==(mask&focus) and (z&mask)==mask
                stats['local extreme checks'] += 1


if __name__=='__main__':
    owners()
    for n in range(1,7):
        masks(n)
    local_minima()
    print(dict(stats))
