"""Replay one-NOT circuits with packed input batches. Python 3.12+, no dependencies."""
from functools import reduce
from itertools import combinations, product
from operator import and_, or_


class Gates:
    """One integer bit per word, no constant folding or free complemented inputs."""
    def __init__(self, size):
        self.top = (1 << size) - 1
        self.gates = self.nots = 0

    def merge(self, op, values, base):
        vals = tuple(values)
        self.gates += max(0, len(vals) - 1)
        return reduce(op, vals, base)

    def both(self, *values):
        return self.merge(and_, values, self.top)

    def either(self, *values):
        return self.merge(or_, values, 0)

    def inv(self, x):
        self.gates += 1
        self.nots += 1
        return x ^ self.top


def stars(n):
    return [tuple(u for u in range(n) if u != w) for w in range(n)]


def bit(t, i):
    return (t >> i) & 1


def dot(s, a):
    return (s & a).bit_count() % 2


def raw_test(g, z):
    a, o = g.both, g.either
    seen, many = z[0][0], 0
    for p in z[0][1:]:
        seen, many = o(seen, p), o(many, 0, a(seen, p))
    return a(seen, g.inv(many))


def alice(g, z):
    a, o = g.both, g.either
    adj = stars(len(z))
    flag = {(w, u, b): o(*(z[w][t] for t in range(len(z[w])) if bit(t, i) == b))
            for w, neighbors in enumerate(adj) for i, u in enumerate(neighbors)
            for b in (0, 1)}
    conflict = o(*(a(flag[w, u, b], flag[u, w, 1-b])
                   for w, u in combinations(range(len(z)), 2) for b in (0, 1)))
    return a(g.inv(conflict), *(o(*row) for row in z))


def pairs(g, z):
    a, o = g.both, g.either
    adj = stars(len(z))
    ts = range(len(z[0]))
    triple = o(*(a(*p) for row in z for p in combinations(row, 3)))
    def agrees(i, t, j, u):
        if i == j:
            return t == u
        return bit(t, adj[i].index(j)) == bit(u, adj[j].index(i))

    r = {(i, t, j, u): a(z[i][t], z[j][u]) if agrees(i, t, j, u) else 0
         for i, t, j, u in product(range(len(z)), ts, range(len(z)), ts)}
    for k in reversed(range(1, len(z))):
        r = {(i, t, j, u): a(p, o(*(a(r[i,t,k,s], r[k,s,k,s], r[k,s,j,u])
                                    for s in ts)))
             for (i, t, j, u), p in r.items() if i < k and j < k}
    return a(g.inv(triple), o(*(r[0,t,0,t] for t in ts)))


def bob(g, z, exceptions=0):
    """One monotone producer gates the parity test across all pin choices."""
    a, o = g.both, g.either
    n = len(z)
    adj = stars(n)
    vs = range(n)
    ts = range(len(z[0]))
    labels = tuple(product(range(1, len(z[0])), (0, 1)))
    sites = list(product(vs, labels))
    initial = {(w, (s,b)): o(*(z[w][t] for t in ts if dot(s,t) != b))
               for w, (s,b) in sites}

    def prune(r):
        for _ in sites:
            absent = {(w,u): a(*(r[w,(s,b)] for s,b in labels if bit(s,i)))
                      for w in vs for i,u in enumerate(adj[w])}
            r = {(w,l): o(r[w,l], *(absent[u,w] for i,u in enumerate(adj[w])
                                    if bit(l[0],i))) for w,l in sites}
        return r

    def even(r):
        idle = [a(*(r[w,l] for l in labels)) for w in vs]
        rhs = {(w,b): a(*(r[w,l] for l in labels if l[1] != b))
               for w in vs for b in (0,1)}
        edge = {(w,u,b): a(*(r[w,l] for l in labels if bit(l[0],i) != b))
                for w in vs for i,u in enumerate(adj[w]) for b in (0,1)}
        pos = {(w,j): g.top if w == j else 0 for w,j in product(vs, repeat=2)}
        neg = {(w,j): g.top if w != j else 0 for w,j in product(vs, repeat=2)}
        for _ in range(n-1):
            pos = {(w,j): o(p, *(a(edge[w,u,1], pos[u,j]) for u in adj[w]))
                   for (w,j),p in pos.items()}
            neg = {(w,j): a(p, *(o(edge[w,u,0], neg[u,j]) for u in adj[w]))
                   for (w,j),p in neg.items()}
        ok = []
        for w in vs:
            parts = [(o(neg[w,j],rhs[j,0]), a(pos[w,j],rhs[j,1])) for j in vs]
            zero, one = parts[0]
            for p,q in parts[1:]:
                zero, one = o(a(zero,p),a(one,q)), o(a(zero,q),a(one,p))
            ok.append(o(idle[w],zero))
        return a(*ok)

    r = prune(initial)
    unique = [a(*(o(r[w,l],r[w,j]) for l,j in combinations(labels,2))) for w in vs]
    guards, answers = [], []
    for fixed in combinations(vs, exceptions):
        guards.append(a(*(unique[w] for w in vs if w not in fixed)))
        if fixed:
            choices = []
            for pins in product((None,) + labels, repeat=len(fixed)):
                keep = dict(zip(fixed,pins))
                restricted = {p: g.top if p[0] in keep and keep[p[0]] != p[1] else v
                              for p,v in r.items()}
                choices.append(even(prune(restricted)))
            answers.append(a(guards[-1],*choices))
        else:
            answers.append(even(r))
    q = o(*guards)
    return a(*(o(*row) for row in z), o(g.inv(q), o(*answers))), q


def generators(n):
    """Direct images from assignments and uncompressed table bits on K_n."""
    edges = list(combinations(range(n),2))
    inc = [[i for i,e in enumerate(edges) if w in e] for w in range(n)]
    d = 1 << (n-1)
    aa = {sum(1 << (w*d + sum(bit(x,e) << i for i,e in enumerate(es)))
              for w,es in enumerate(inc)) for x in range(1 << len(edges))}
    bb = {sum(1 << (w*d + t) for w,es in enumerate(inc) for t in range(d)
              if sum(bit(x,2*e+bit(t,i)) for i,e in enumerate(es)) % 2 == (w == 0))
          for x in range(1 << (2*len(edges)))}
    return aa,bb


def packed(n, words):
    d = 1 << (n-1)
    cols = [sum(bit(x,i) << j for j,x in enumerate(words)) for i in range(n*d)]
    return [cols[i:i+d] for i in range(0,n*d,d)]


def triangle():
    aa,bb = generators(3)
    words = range(4096)
    z = packed(3,words)
    def mask(test):
        return sum(1 << i for i in words if test(i))

    up = mask(lambda x: any(x & y == y for y in aa))
    down = mask(lambda x: any(x & y == x for y in bb))
    assert up & down == 0
    two = mask(lambda x: all(((x >> i) & 15).bit_count() <= 2 for i in (0,4,8)))
    present = mask(lambda x: all((x >> i) & 15 for i in (0,4,8)))
    for name, circuit, expected in (("raw A",alice,mask(aa.__contains__)),
                                    ("pairs",pairs,up & two)):
        g = Gates(len(words))
        assert circuit(g,z) == expected and g.nots == 1
        print("triangle",name,"gates",g.gates)
    prev = 0
    for k in range(4):
        g = Gates(len(words))
        result,q = bob(g,z,k)
        assert not prev & ~q and g.nots == 1
        assert result == (present & (~q | ~down))
        assert all(not bit(result,y) for y in bb)
        assert not up & ~result
        prev = q
        print("triangle Bob",k,"gates",g.gates,"missed negatives",(down & result).bit_count())
    assert prev == g.top
    print("triangle exhaustive",len(words),"raw",len(aa),len(bb),
          "closures",up.bit_count(),down.bit_count())


def variable(index, count):
    """Packed truth column for the index-th input, low assignment first."""
    period = 1 << index
    return int(("1"*period + "0"*period) * (count // (2*period)), 2)


def complete_five():
    # All 2^10 Alice words and all 2^14 Bob words. Connectedness lets r
    # range over all odd patterns independently of the edge slopes.
    n, d = 5, 16
    edges = list(combinations(range(n),2))
    inc = [[e for e,p in enumerate(edges) if w in p] for w in range(n)]
    az = [sum(1 << (w*d + sum(bit(x,e) << i for i,e in enumerate(es)))
              for w,es in enumerate(inc)) for x in range(1024)]
    assert len(set(az)) == 1024
    za = packed(n,az)
    m = 1 << 14
    top = (1 << m) - 1
    var = [variable(i,m) for i in range(14)]
    r = var[10:] + [reduce(int.__xor__,var[10:],top)]
    zb = [[reduce(int.__xor__, (var[e] for i,e in enumerate(es) if bit(t,i)), top ^ r[w])
           for t in range(d)] for w,es in enumerate(inc)]
    for z, size, want in ((za,1024,(1 << 1024)-1), (zb,m,0)):
        costs = []
        for circuit in (raw_test, alice, pairs, bob):
            g = Gates(size)
            result = circuit(g,z)
            if circuit is bob:
                result = result[0]
            assert result == want and g.nots == 1
            costs.append(g.gates)
        assert costs[:2] == [62,400]
        print("K5 generator words",size,"gates",costs)

    # Insert one extra tuple per row in every possible uniform position.
    for shift in range(1,d):
        z = [[x | row[i ^ shift] for i,x in enumerate(row)] for row in za]
        g = Gates(1024)
        assert pairs(g,z) == g.top and alice(g,z) == 0 and raw_test(g,z) == 0

    # For a single half row and every incident mask and RHS, check every
    # number of deletions up through four by intersecting with other equations.
    counts = [0]*5
    for s,b in product(range(1,16),(0,1)):
        half = [t for t in range(d) if dot(s,t) == b]
        for j in range(5):
            for keep in combinations(half,8-j):
                many = any(all(dot(l,t) == dot(l,keep[0]) for t in keep)
                           for l in range(1,16) if l != s)
                if j < 4:
                    assert not many
                counts[j] += many
    assert counts == [0,0,0,0,420]
    print("K5 ambiguous half-row erasures by count",counts)

    # The first 3, then 4, deletions on an all-active negative.
    for j in (3,4):
        z = [[int(t.bit_count() % 2 == (w == 0)) for t in range(16)] for w in range(n)]
        drop = [i for i in range(16) if z[0][i] and i % 2][:j]
        for i in drop:
            z[0][i] = 0
        assert bob(Gates(1),z) == (int(j == 4),int(j == 3))
    print("K5 first false positive for the basic Bob guard at 4 deletions")


if __name__ == "__main__":
    assert __debug__
    triangle()
    complete_five()
