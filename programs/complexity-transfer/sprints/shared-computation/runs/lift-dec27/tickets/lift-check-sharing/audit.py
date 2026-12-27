"""Independent finite tests for the two-rail gate and sharing statement."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import comb, prod


def op(kind, a, b):
    assert kind in ("&", "|")
    return a & b if kind == "&" else a | b


# A source is a constant or a literal port. All other nodes have two inputs.
class Graph:
    def __init__(self):
        self.nodes = []

    def add(self, *args):
        self.nodes.append(args)
        return len(self.nodes)-1

    def local(self, node, rails):
        kind, *args = node
        if kind == "rail":
            return rails[args[0]]
        if kind == "bit":
            return args[0]
        if kind == "formula":
            return fval(args[0], rails)
        raise ValueError(kind)

    def values(self, rails):
        values = []
        for node in self.nodes:
            if node[0] in ("&", "|"):
                gate, u, v = node
                values.append(op(gate, values[u], values[v]))
            else:
                values.append(self.local(node, rails))
        return values


def fval(t, rails):
    if t[0] == "rail":
        return rails[t[1]]
    if t[0] == "bit":
        return t[1]
    return op(t[0], fval(t[1], rails), fval(t[2], rails))


def leaves(t):
    return 1 if len(t) == 2 else leaves(t[1]) + leaves(t[2])


def compress(graph, output):
    nodes = graph.nodes
    seen, used = set(), Counter()
    # Count each physical input port once, even in a repeated pair.
    todo = [output]
    while todo:
        u = todo.pop()
        if u not in seen:
            seen.add(u)
            if len(nodes[u]) == 3:
                used.update(nodes[u][1:])
                todo.extend(nodes[u][1:])
    gates = {u for u in seen if len(nodes[u]) == 3}
    shared = {u for u in gates if used[u] >= 2}
    g = len(gates)
    e = sum(used[u]-1 for u in shared)
    if g:
        assert e == g+1-sum(used[u] for u in seen-gates)
    refs = sum(used[u] for u in shared)
    assert refs == e+len(shared) <= 2*e
    public = Graph()
    exposed = {}
    charged = Counter()
    ports = Counter()

    def display(u, root):
        if u in shared and u != root:
            ports[u] += 1
            return ("ref",u)
        if u not in gates:
            return nodes[u]
        charged[u] += 1
        kind, l, r = nodes[u]
        return (kind,display(l,root),display(r,root))

    def count(t):
        if len(t) == 2:
            return int(t[0] == "ref")
        return count(t[1])+count(t[2])

    def private(t):
        assert count(t) == 0 and leaves(t) <= g+1
        return public.add("formula",t)

    def expose(t):
        if not count(t):
            return private(t)
        chain = []
        while len(t) == 3:
            kind, a, b = t
            if count(a) and count(b):
                low = public.add(kind, expose(a), expose(b))
                break
            if not count(a):
                a, b = b, a
            assert not count(b)
            chain.append((kind,b))
            t = a
        else:
            assert t[0] == "ref"
            low = exposed[t[1]]
        def plug(bit):
            val = ("bit",bit)
            for kind, side in reversed(chain):
                val = (kind,val,side)
            return private(val)
        return public.add("|",plug(0),public.add("&",low,plug(1)))

    for root in sorted(shared | {output}):
        t = display(root,root)
        prev = len(public.nodes)
        exposed[root] = expose(t)
        j = count(t)
        assert len(public.nodes)-prev == (9*j-5 if j else 1)
    assert charged == Counter(gates)
    assert ports == Counter({u:used[u] for u in shared})
    assert len(public.nodes) <= 19*e+1
    return public, exposed, g, e


def verify(graph, root, data):
    pub, exposed, g, e = compress(graph,root)
    for rails in data:
        v, t = graph.values(rails), pub.values(rails)
        for i, j in exposed.items():
            assert v[i] == t[j]
    return g,e,len(pub.nodes)


def small():
    # All ordered descriptions with a final output, two primary rails,
    # free constants, all pin repetitions and up to three gates.
    graph = Graph()
    for i in range(2):
        graph.add("rail",i)
        graph.add("bit",i)
    totals = Counter()
    def visit(depth):
        for gate,u,v in product(("&","|"),range(len(graph.nodes)),range(len(graph.nodes))):
            root = graph.add(gate,u,v)
            g,e,_ = verify(graph,root,product((0,1),repeat=2))
            totals[depth] += 1
            totals["shared"] += e > 0
            totals["pruned"] += g < depth
            if depth < 3:
                visit(depth+1)
            graph.nodes.pop()
    for i in range(4):
        assert verify(graph,i,product((0,1),repeat=2)) == (0,0,1)
    visit(1)
    print("ordered descriptions",dict(totals))


def parity(n, mode):
    d = Graph()
    for u in range(2*n):
        d.add("rail",u)
    zero = d.add("bit",0)
    one = d.add("bit",1)
    if mode == "tree":
        def term(bits):
            x = bits[0]
            for i,b in enumerate(bits[1:],1):
                x = d.add("&",x,2*i+b)
            return x
        root = zero
        for bits in product(range(2),repeat=5):
            if sum(bits) % 2 == 0:
                root = d.add("|",root,term(bits))
    else:
        even,odd = 0,1
        for i in range(1,5):
            a,b = 2*i,2*i+1
            x = d.add("|",d.add("&",even,a),d.add("&",odd,b))
            y = d.add("|",d.add("&",even,b),d.add("&",odd,a))
            even,odd = x,y
        root = even
    if mode == "parallel":
        for _ in range(12):
            root = d.add("|",root,root)
    if mode == "diamonds":
        for i in range(8):
            left = d.add("&",root,one)
            other = d.add("|",d.add("&",root,i),zero)
            root = d.add("|",left,other)
    if mode == "long":
        # Private steps with recurring inputs, including complementary signs.
        for i in range(40):
            left = d.add("&",root,d.add("|",2*(i%n),2*(i%n)+1))
            root = d.add("|",left,zero)
        root = d.add("&",root,root)
    d.add("|",root,root)  # unused, including both wires to the output
    return d,root


def table_checks():
    n=8
    def rails(w):
        return tuple(int(x == b or x == 2) for x in w for b in (0,1))
    def sign(w,i):
        return (1,-1,0)[w[i]]
    def chi(w,S):
        return prod(sign(w,i) for i in S)
    def accepts(w):
        return 2 in w[:5] or chi(w,range(5)) == 1
    rows = {w:2+chi(w,range(3,8)) for w in product((0,1),repeat=n) if accepts(w)}
    rd = sum(rows.values())
    assert set(rows.values()) == {1,3}
    C = 0
    for j in range(5):
        for S in combinations(range(n),j):
            hist = Counter()
            for w,weight in rows.items():
                hist[tuple(w[i] for i in S)] += weight
            assert len(hist) == 2**j and set(hist.values()) == {rd//(2**j)}
            C += len(hist)
    print("nonuniform row law", len(rows), "patterns", C)
    mon = [S for j in range(3) for S in combinations(range(n),j)]
    inputs = {w:rails(w) for w in product(range(3),repeat=n)}
    chars = {w:[chi(w,S) for S in mon] for w in inputs}
    @cache
    def moment(group,weighted):
        return tuple(sum(chars[w][i]*(rows[w] if weighted else 1) for w in group)
                     for i in range(len(mon)))
    for mode in ("tree","shared","parallel","diamonds","long"):
        d,root = parity(n,mode)
        pub,exposed,g,e = compress(d,root)
        output = exposed[root]
        values = {}
        for w,word in inputs.items():
            val = d.values(word)
            values[w] = pub.values(word)
            assert all(val[i] == values[w][j] for i,j in exposed.items())
            assert val[root] == accepts(w)
        assert all(values[w][output] for w in rows)
        print(mode,"g,e,public",g,e,len(pub.nodes))
        for h in (0,1,2,3,4):
            cols = [y for y in inputs if y.count(2) == h]
            cd = comb(n,h)*2**(n-h)
            bad = tuple(y for y in cols if not values[y][output])
            assert len(cols) == cd
            assert 2*len(bad)*comb(n,h) == cd*comb(n-5,h)
            if not bad:
                continue
            # The obvious overlapping cover has zero total signed value.
            # It still covers every pair, since no accepted row agrees with
            # a rejected word everywhere outside its stars.
            for x in rows:
                assert all(any(y[i] == 1-x[i] for i in range(n)) for y in bad)
            for i,a in product(range(n),range(2)):
                U = moment(tuple(x for x in rows if x[i]==a), True)
                V = moment(tuple(y for y in bad if y[i]==1-a), False)
                assert sum(x*y for x,y in zip(U,V)) == 0
            totals = Counter()
            def leaf(R,B,rail):
                i,a = divmod(rail,2)
                assert all(x[i]==a for x in R)
                assert all(y[i]==1-a for y in B)
                U,V = moment(R,True),moment(B,False)
                val = sum(x*y for x,y in zip(U,V))
                boundary = sum(x*y for S,x,y in zip(mon,U,V) if i not in S and len(S)==2)
                assert val == boundary
                mass = U[0]*V[0]
                assert 2*val**2*comb(n,h) <= comb(n-3,h)*mass*rd*cd
                totals["leaves"] += 1
                totals["mass"] += mass
                totals["value"] += val
            def descend(R,B,f):
                if not R or not B:
                    return
                if f[0]=="rail":
                    leaf(R,B,f[1])
                    return
                assert f[0]!="bit"
                _,l,r = f
                if f[0]=="|":
                    yes = tuple(x for x in R if fval(l,inputs[x]))
                    no = tuple(x for x in R if not fval(l,inputs[x]))
                    descend(yes,B,l)
                    descend(no,B,r)
                else:
                    yes = tuple(y for y in B if fval(l,inputs[y]))
                    no = tuple(y for y in B if not fval(l,inputs[y]))
                    descend(R,no,l)
                    descend(R,yes,r)
            def group(words,marks):
                fibers = defaultdict(list)
                for w in words:
                    fibers[tuple(values[w][v] for v in marks)].append(w)
                return [tuple(c) for c in fibers.values()]
            # A simple legal strategy for the direction check. No optimal
            # pebbling or asymptotic cost assertion is made for these plays.
            def walk(R,B,v,M):
                assert all(values[x][v] for x in R) and not any(values[y][v] for y in B)
                node = pub.nodes[v]
                if node[0]=="formula":
                    totals["public leaves"] += 1
                    descend(R,B,node[1])
                    return
                new = sorted(set(node[1:])-M)
                assert new
                for A,C in product(group(R,new),group(B,new)):
                    x,y = A[0],C[0]
                    w = min(u for u in M.union(new,{output}) if values[x][u] and not values[y][u])
                    assert w==v or w in new
                    walk(A,C,w,M.union(new))
            walk(tuple(rows),bad,output,set())
            assert totals["value"] == totals["mass"] == rd*len(bad)
            assert totals["leaves"] <= (g+1)*totals["public leaves"]
            assert 2*len(bad)*comb(n,h) <= totals["leaves"]*cd*comb(n-3,h)
            print("h,public leaves,refined leaves",h,totals["public leaves"],totals["leaves"])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    small()
    table_checks()
