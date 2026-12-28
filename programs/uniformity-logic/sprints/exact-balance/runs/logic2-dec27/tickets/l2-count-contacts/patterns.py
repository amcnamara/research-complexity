"""Enumerate quotients of an immersed three-arm pattern, with orientable edges."""
from itertools import permutations
from collections import Counter

arcs = [(u,v) for a in (2,4,6) for u,v in [(0,a), (a,a+1), (a+1,1)]]


def parts(values, k=0):
    if not values:
        yield ()
    else:
        for a in range(k+1):
            for t in parts(values-1, max(k, a+1)):
                yield (a,)+t


def immersions(p):
    deg = [0]*(1+max(p))
    edges, lift = [], []
    busy = [set() for _ in p]

    def extend(i):
        if i == len(arcs):
            yield tuple(lift)
            return
        u, v = arcs[i]
        a, b = p[u], p[v]
        for k in range(1, len(edges)+2):
            new = k > len(edges)
            if new:
                if deg[a] >= 3 or deg[b] >= 3 or (a == b and deg[a] >= 2):
                    break
                deg[a] += 1
                deg[b] += 1
                edges.append((a,b))
            for w in ((k,) if new else (k,-k)):
                x,y = edges[k-1]
                if (x,y) != ((a,b) if w > 0 else (b,a)):
                    continue
                if w in busy[u] or -w in busy[v]:
                    continue
                busy[u].add(w)
                busy[v].add(-w)
                lift.append(w)
                yield from extend(i+1)
                lift.pop()
                busy[v].remove(-w)
                busy[u].remove(w)
            if new:
                deg[a] -= 1
                deg[b] -= 1
                edges.pop()
    yield from extend(0)


def standard(x):
    m = {}
    def f(y):
        if abs(y) not in m:
            m[abs(y)] = (len(m)+1)*(1 if y>=0 else -1)
        return m[abs(y)]*(1 if y>=0 else -1)
    return tuple(f(y) for y in x)


def reverse(x):
    return tuple(-y for y in reversed(x))


def key(p, w):
    def orders():
        for order in permutations((0,1,2)):
            for swap in (0,1):
                vs = [swap,1-swap]
                es = []
                for j in order:
                    vs += [2+2*j+swap,3+2*j-swap]
                    a = w[j*3:j*3+3]
                    es.extend(reverse(a) if swap else a)
                yield standard([p[r] for r in vs]), standard(es)
    return min(orders())


def all_types():
    return sorted({key(p,w) for p in parts(8) for w in immersions(p)})


def seal(p, w):
    """Force a finite closed set by equality and determinism on short walks."""
    proto = {c: set() for c in set(p)}
    dest = {}
    for (a, b), step in zip(arcs, w):
        for x,y,k in ((a,b,step), (b,a,-step)):
            proto[p[x]].add(k)
            if k in dest:
                assert dest[k] == p[y]
            dest[k] = p[y]
    assert all(len(v)==3 for v in proto.values())
    assert min(Counter(p).values()) >= 2
    state = [p[0]]
    adj = [{}]
    parent = [0]

    def find(a):
        while parent[a] != a:
            a = parent[a]
        return a

    def equal(a, b):
        a, b = find(a), find(b)
        assert state[a] == state[b]
        if a != b:
            parent[b] = a
            for k, y in adj[b].items():
                put(a,k,y)

    def put(a,k,b):
        a = find(a)
        if k in adj[a]:
            equal(adj[a][k],b)
        else:
            adj[a][k] = b

    def move(a, k):
        a = find(a)
        assert k in proto[state[a]]
        if k not in adj[a]:
            b = len(state)
            parent.append(b)
            state.append(dest[k])
            adj.append({})
            put(a,k,b)
            put(b,-k,a)
        return find(adj[a][k])

    for i in range(1,21):
        # Each new representative has a defining path of length at most 4*i.
        for a in range(len(state)):
            for k in sorted(proto[state[a]]):
                move(a,k)
        for a in range(len(state)):
            if state[a] != p[0]:
                continue
            ends = []
            for j in (0,3,6):
                z = a
                for k in w[j:j+3]:
                    z = move(z,k)
                ends.append(z)
            for b in ends[1:]:
                equal(ends[0],b)
        roots = {find(a) for a in range(len(state))}
        if all(set(adj[a]) == proto[state[a]] for a in roots):
            return i, len(roots)
    raise AssertionError('no certificate')


if __name__ == '__main__':
    types = all_types()
    print('total',len(types))
    assert len(types) == 15
    for i,(p,w) in enumerate(types,1):
        s = seal(p,w) if i in (1,6,7,9,10) else ''
        print(i, ''.join(map(str,p)), ' '.join(map(str,w)), s)
