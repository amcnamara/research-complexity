"""Finite author checks. Integer forward values, slopes and net adjoints."""
from itertools import combinations, product
from random import Random

# Small tape with a single affine bypass for each binary maximum.
class Wire:
    def __init__(self, value, slope=0, edges=(), tag=None):
        self.v, self.s, self.edges = value, slope, edges
        self.tag, self.a = tag, 0
        tape.append(self)

    def __add__(self, y):
        if isinstance(y, int):
            assert y == 0
            return self
        return Wire(self.v+y.v, self.s+y.s, ((self, 1), (y, 1)))

    __radd__ = __add__

    def __rmul__(self, c):
        return Wire(c*self.v, c*self.s, ((self, c),))

    def __sub__(self, y):
        return self + (-1)*y

    def pos(self, name="aux"):
        b = int(self.v > 0)
        gates.append(Wire(b*self.v, b*self.s, ((self, b),), name))
        return gates[-1]

    def __abs__(self):
        return 2*self.pos() - self


def mx(seq):
    it = iter(seq)
    z = next(it)
    for x in it:
        z = z + (x-z).pos()
    return z


def mn(seq):
    return (-1)*mx((-1)*x for x in seq)


def mat2(q, r, u):
    # 2 by 2 seven-product example, grouping positive and negative coefficients.
    # Each group holds at most two flags, and |v| <= 2u.
    def leaf(plus, minus, v):
        def times(group):
            z = sum(group)
            out = 0
            for weight in (2, 1):
                a = z - (weight-1)*u
                b = a.pos() - (a-u).pos()
                z = z - weight*b
                c = 3*(2*b-u)
                out += weight*((v+c).pos() - c.pos())
            return out
        return times(plus) - times(minus) if minus else times(plus)

    (a, b), (c, d) = q
    (e, f), (g, h) = r
    i = leaf([a, d], [], e+h)
    j = leaf([c, d], [], e)
    k = leaf([a], [], f-h)
    l = leaf([d], [], g-e)
    s = leaf([a, b], [], h)
    t = leaf([c], [a], e+f)
    v = leaf([b], [d], g+h)
    return ((i+l-s+v, k+s), (j+l, i-j+k+t))


def transform(w, groups, full):
    s, x, y = groups
    k = mx(abs(w[j, a]) for j in s for a in x+y)
    rows = []
    for j in s:
        pri = abs(w[j,]-k+sum(w[j, a].pos() for a in x+y))
        dev = mn(sum(abs(abs(w[j, a])-k) for a in b)
                 + sum(abs(w[j, a]) for a in other)
                 for b, other in ((x, y), (y, x)))
        rows.append(pri + dev)
    extra = list(combinations(x, 2)) + list(combinations(y, 2)) if full else []
    bank = sum(abs(w[i,]) for i in x+y) + sum(abs(w[e]) for e in extra+list(product(x,y)))
    err = mx(rows + [bank] + [abs(w[e]+2*k) for e in combinations(s, 2)])
    p = k - 16*err
    u = p.pos("scale")
    out = w.copy()
    r = {}
    for a,b in product(x,y):
        z = w[a,b]
        r[a,b] = (z+u).pos(("clip", a, b)) - (z-u).pos() - u
        out[a,b] = z - r[a,b]
    for fixed, free in ((x,y),(y,x)):
        def flag(a):
            v = 4*a - 2*k
            return v.pos() - (v-u).pos()
        q = [[flag(w[j,a]) for a in fixed] for j in s]
        z = [[r[min(a,b), max(a,b)] for b in free] for a in fixed]
        if len(x) == 2:
            v = mat2(q, z, u)
        else:
            # One bit per bank.
            v = []
            for row in q:
                c = 2*(2*row[0]-u)
                v.append([(z[0][0]+c).pos()-c.pos()])
        for j in s:
            for i,b in enumerate(free):
                c = (len(x)+1)*p
                out[j,b] = w[j,b] + (v[j][i]+c).pos(("pass", j,b)) - c.pos(("base", j,b))
    return out, p.v, u.v


def inner(w, groups):
    # Lower estimate on the projected prices, exact in two different regions.
    s, x, y = groups
    zeroed = mx(w[j,] + sum((w[a,]+w[j,a]).pos() for a in x+y) for j in s)
    zeroed = zeroed - 2*sum(abs(w[a,b]) for a,b in product(x,y))
    losses = {a: (w[a,].pos(), (-1*w[a,]).pos()) for a in s+x+y}
    separate = sum(t[0] for t in losses.values())
    for e in w:
        if len(e) == 2:
            a, b = e
            separate += mn(losses[a][i]+losses[b][j]+(i*j)*w[e]
                           for i,j in product((0,1), repeat=2))
    return mx((zeroed, separate))


def execute(price, groups, slope=None, full=False):
    tape.clear()
    gates.clear()
    w = {e: Wire(v, (slope or {}).get(e,0)) for e,v in price.items()}
    tr, p, u = transform(w, groups, full)
    border = len(gates)
    if not full:
        f = inner(tr, groups)
        f.a = 1
        for g in reversed(tape):
            for h, c in g.edges:
                h.a += c*g.a
    data = [(g.tag, g.edges[0][1], g.edges[0][0].v, g.edges[0][0].s, g.a)
            for g in gates]
    return (None if full else f.v), {e:v.v for e,v in tr.items()}, p, u, border, data


def winners(w, words):
    values = {c:sum(w[e] for e in edges) for c, edges in words.items()}
    h = max(values.values())
    return h, {c for c,t in values.items() if t == h}


def run(m, full):
    n = 2+2*m
    s = (0,1)
    x, y = tuple(range(2,2+m)), tuple(range(2+m,n))
    groups = s,x,y
    keys = [(i,) for i in range(n)] + [e for e in combinations(range(n),2)
             if full or not any(set(e) <= set(b) for b in (x,y))]
    words = {c:[e for e in keys if all(c[i] for i in e)]
             for c in product((0,1), repeat=n)}
    probes = {}
    switches = hit = boundaries = 0
    if not full:
        for c in words:
            w = {e: (2*c[e[0]]-1)*4096 if len(e)==1 else -1 for e in keys}
            f, tr, p, _, _, data = execute(w, groups)
            assert w == tr and p < 0 and winners(w,words) == (f,{c})
            if sum(c[:2]) == 1:
                probes[c] = data
    rng = Random(17)
    patterns = list(product((x,y), product((0,1), repeat=m)))
    cases = 0
    for choices in product(patterns, repeat=2):
        center = dict.fromkeys(keys,0)
        k = 4096
        center[0,1] = -2*k
        for j,(bank,q) in enumerate(choices):
            center[j,] = k*(1-sum(q))
            for a,b in zip(bank,q):
                center[j,a] = k*(2*b-1)
        win = {c for c in words if sum(c[:2])==1 and
               all(not c[j] or tuple(c[a] for a in b)==q for j,(b,q) in enumerate(choices))}
        assert winners(center,words) == (k,win)
        if m == 1 and choices == ((x,(0,)),(y,(1,))):
            # A=XY-s_2 X vanishes on the full hull, including this barycenter.
            assert sorted(c[2]*c[3] for c in win) == [0,0,0,1]
            assert sum(c[2]*c[3]-c[1]*c[2] for c in win) == 0
            atom = (1,0,0,1)
            false_edges = words[atom]+[(2,3)]
            assert atom in win and sum(center[e] for e in false_edges)==k
            reading = {(2,3):1, (1,2):-1}
            assert sum(reading.get(e,0) for e in false_edges)==1
            assert all(sum(reading.get(e,0) for e in words[c])==0 for c in win)
        arows = []
        for i,j in product(range(m),repeat=2):
            a = {(x[i],y[j]):1}
            for l,(b,q) in enumerate(choices):
                a[l,y[j] if b==x else x[i]] = -q[i if b==x else j]
            arows.append(a)
        ref = {e:v+sum((1<<i)*a.get(e,0) for i,a in enumerate(arows))
               for e,v in center.items()}
        assert winners(ref,words) == (k,win)
        for a in arows:
            f, tr, p, u, border, data = execute(ref,groups,a,full)
            assert p == u > max(ref[i,j] for i,j in product(x,y))
            assert winners(tr,words)==(k,win)
            if full:
                continue
            assert f == k and all(t[3]==0 for t in data[border:])
            for c, probe in probes.items():
                charge = 0
                cancel = 0
                for pos, ((label,t,g,ds,_),(_,b,_,_,adj)) in enumerate(zip(data,probe,strict=True)):
                    coeff = (b-t)*adj
                    if not coeff or (not g and not ds):
                        continue
                    if isinstance(label, tuple):
                        name,i,j = label
                        assert name in ('clip','base','pass')
                        assert coeff == (-1 if name=='pass' else 1)*c[i]*c[j]
                    elif label == 'scale':
                        assert coeff == -sum(c[i]*c[j] for i,j in product(x,y))
                    else:
                        assert pos >= border and ds == 0
                    charge += coeff*ds
                    cancel += coeff*g
                assert charge == sum(a.get(e,0) for e in words[c])
                if c in win:
                    assert cancel == 0
                    hit += 1
                switches += 1
        for rad in (0,1,3,15,40,300,5000):
            w = {e:v+rng.randint(-rad,rad) for e,v in center.items()}
            f,tr,p,u,_,_ = execute(w,groups,full=full)
            true = winners(w,words)
            assert winners(tr,words)==true
            if p <= 0:
                assert tr == w
            if not full:
                assert f <= true[0]
                if u > max(abs(w[i,j]) for i,j in product(x,y)):
                    assert f == true[0]
            cases += 1
        for z in (240,241,255,256,257):
            w = center | {(x[0],y[0]):z}
            _,tr,p,u,_,_ = execute(w,groups,full=full)
            assert p == k-16*z and winners(tr,words) == winners(w,words)
            boundaries += int(0 < u < z)
    print("full" if full else "projection", m, "prices", cases, "partial clips", boundaries,
          "switch rows", switches, "winner rows", hit, "wrapper gates", border)


if __name__ == "__main__":
    tape, gates = [], []
    for size in (1,2):
        for extended in (False,True):
            run(size,extended)
