"""Finite test at the interface of the signed readout. Python 3, exact integers."""
from itertools import combinations, product
from fractions import Fraction as Q


def data(b):
    edges = list(combinations(range(b), 2))
    rows = []
    for i in range(b):
        for a in (-1, 1):
            rows.append({i: a})
    for k, (i, j) in enumerate(edges, b):
        for a, c in product((-1, 1), repeat=2):
            rows.append({i: a, j: c, k: a*c})
    return edges, rows  # F(v) = 1 + row dot v


def slacks(rows, v):
    return [1 + sum(c*v[k] for k, c in r.items()) for r in rows]


def vertices(b):
    edges, rows = data(b)
    for t in product((-1, 0, 1), repeat=b):
        half = [i for i in range(b) if not t[i]]
        for signs in product((-1, 1), repeat=len(half)*(len(half)-1)//2):
            C = {e: t[e[0]]*t[e[1]] for e in edges}
            C.update(zip(combinations(half, 2), signs))
            if half and not any(C[i,j]*C[i,k]*C[j,k] < 0
                                for i,j,k in combinations(half, 3)):
                continue
            v = t + tuple(C[e] for e in edges)
            assert min(slacks(rows, v)) == 0
            yield v


def rank(matrix):
    pivots = {}
    for row in matrix:
        r = list(map(Q, row))
        for k, x in enumerate(r):
            if x:
                if k not in pivots:
                    pivots[k] = [a/x for a in r]
                    break
                r[:] = [a-x*b for a,b in zip(r,pivots[k])]
    return len(pivots)


def read(b, v, y, lam, tag, node, control, policy):
    """Tape for the *actual* masked gates and switches, with independent ties."""
    edges, rows = data(b)
    val, tape, branches = [], [], []
    def wire(terms=(), init=0, hinge=False):
        terms = list(terms)
        value = init + sum(c*val[j] for c,j in terms)
        if hinge:
            branches.append(int(value > 0) if value else policy(len(branches)))
            deriv = branches[-1]
            value = max(0, value)
        else:
            deriv = 1
        val.append(value)
        tape.append((terms, deriv, hinge))
        return len(val)-1

    def port(x):
        return [wire(init=t) for t in x]

    def switch(u, g, oriented=False):
        a = wire([(1,u), (1,g)], hinge=True)
        c = wire([(1,g)], hinge=True)
        return wire([(2,a), (-2,c), (-1,u)] if oriented else [(1,a), (-1,c)])

    raw = port(y)
    mult, margin, first, second = map(port, (lam, tag, control, node))
    masked = [wire([(1,x),(-1,t)], hinge=True) for x,t in zip(mult,margin)]
    residual = [wire([(1,raw[k])] + [(r[k],m) for r,m in zip(rows,masked) if k in r])
                for k in range(len(v))]
    assert all(val[i] == 0 for i in residual)
    u = [switch(x, g, True) for x,g in zip(residual,first)]
    readouts = []
    for i in range(b):
        subtotal = wire([(1,u[i])] + [(1,u[k]) for k,e in enumerate(edges,b) if i in e])
        readouts.append(switch(subtotal,second[i]))
    out = wire([(1,i) for i in masked+readouts] + [(-1,i) for i in u[b:]])
    assert val[out] == sum(a*c for a,c in zip(y,v)) == sum(lam)
    adj = [0]*len(tape)
    adj[out] = 1
    passed = []
    for i in reversed(range(len(tape))):
        terms, bit, hinge = tape[i]
        p = adj[i]*bit
        if hinge:
            passed.append(p)
        for c,j in terms:
            adj[j] += c*p
    assert tuple(adj[i] for i in raw) == tuple(v)
    assert all(adj[i] == 0 for i in mult+margin+first+second)
    theta = [abs(x) for x in v[:b]]
    amp = theta + [theta[i]+theta[j]-1 for i,j in edges]
    expect = [0]*len(lam)
    for a,x in zip(amp,v):
        expect.extend([a+x, -a-x])
    for a in theta:
        expect.extend([a,-a])
    assert passed[::-1] == expect
    return expect


def check():
    for b in (3,4,5):
        edges, rows = data(b)
        d = b + len(edges)
        vectors = []
        tests = 0
        for v in vertices(b):
            f = slacks(rows,v)
            lam = [(1+k%5 if not x else 0) for k,x in enumerate(f)]
            y = [-sum(m*r.get(j,0) for r,m in zip(rows,lam)) for j in range(d)]
            theta = [abs(x) for x in v[:b]]
            amp = theta + [theta[i]+theta[j]-1 for i,j in edges]
            control = [a*x for a,x in zip(amp,v)]
            node = [2*a-1 for a in theta]
            for policy in (lambda _: 0, lambda _: 1, lambda k: k%2, lambda k: 1-k%2):
                p = read(b, v, y, lam, f, node, control, policy)
                tests += 1
            vectors.append([1]+p)
        assert rank(vectors)-1 == d + (1 if b == 3 else b)
        print(b, "vertices", len(vectors), "tapes", tests, "affine rank", rank(vectors)-1)


if __name__ == "__main__":
    check()
