"""Fixed locality-two wiring for every comparison in the duplication bound."""
from itertools import product


def template(m, i, *, calibration=False, r=0, a=0, b=0, c=0, e=0, f=0, pin=False):
    q, u, w, j = 0, 1, 2, i+1
    def gate(x, y, op):
        return (x, y, tuple(int(op(l,t)) for l,t in product((0,1), repeat=2)))
    blank = gate(q, u, lambda x,y: 0)
    S, P = [blank]*m, [blank]*m
    for l in range(3, m-1, 2):
        S[l+1] = P[l+1] = gate(l, l+1, lambda x,y: 0)
    if calibration:
        S[q] = gate(q, u, lambda x,y: x)
        S[u] = gate(q, u, lambda x,y: y)
        S[w] = gate(q, u, lambda x,y: 1)
        P[q] = gate(q, w, lambda x,y: x)
        P[u] = gate(q, u, lambda x,y: y)
        S[i] = (q, u, (r,a,0,b))
    else:
        S[q] = gate(q, u, lambda x,y: 1-c if y else c)
        S[u] = gate(q, u, lambda x,y: 1)
        S[w] = gate(q, u, lambda x,y: y and x == c)
        P[q] = gate(q, w, lambda x,z: c if z else x and x != c)
        P[u] = gate(q, u, lambda x,y: y and x != c)
        S[i] = gate(q, u, lambda x,y: e and y and x == c)
        S[j] = gate(i, j, lambda x,y: y and not pin)
        P[j] = gate(i, j, lambda x,y: x and not y and f)
    return tuple(S+P)


def change(x, y):
    diff = []
    for k,(r,s) in enumerate(zip(x,y)):
        assert r[:2] == s[:2]
        diff.extend((k,t) for t,(a,b) in enumerate(zip(r[2],s[2])) if a != b)
    assert len(diff) == 1
    return diff[0]


def graph(data):
    m = len(data)//2

    def at(rows, v):
        return tuple(row[2*v[a]+v[b]] for a,b,row in rows)

    s, p = data[:m], data[m:]
    zero = (0,)*m
    assert at(p, zero) == zero and at(s, zero) != zero and at(p, at(s, zero)) == zero
    edges = {}
    for v in product((0,1), repeat=m):
        y = at(s,v)
        if at(p,y) == v:
            edges[v] = y
    return edges


def check(m):
    def word(*ones):
        return tuple(int(i in ones) for i in range(m))

    seen, names, count = set(), None, 0
    for i in range(3,m-1,2):
        j = i+1
        def pair(**kw):
            nonlocal names, count
            t = template(m,i,**kw)
            wires = tuple(row[:2] for row in t)
            if names is None:
                names = wires
            assert names == wires and all(x != y for x,y in names)
            count += 1
            return t,graph(t)

        block = set()
        cal = {}
        for r,a,b in product((0,1), repeat=3):
            data, edges = pair(calibration=True,r=r,a=a,b=b)
            cal[r,a,b] = data
            assert edges == {(x,y,0)+(0,)*(m-3):
                             (x,y,1)+(0,)*(i-3)+((r,a,0,b)[2*x+y],)+(0,)*(m-i-1)
                             for x,y in product((0,1), repeat=2)}
        for r,a,b in cal:
            x = cal[r,a,b]
            for y in (cal[1-r,a,b], cal[r,1-a,b], cal[r,a,1-b]):
                block.add(change(x,y))

        for c in (0,1):
            v = word(1, *([0] if c else []))
            z = word(1, *([] if c else [0]))
            vp = word(j,1,*([0] if c else []))
            y = word(1,2, *([] if c else [0]))
            yp = word(i,1,2, *([] if c else [0]))
            special = []
            for f in (0,1):
                data,edges = pair(c=c,e=1,f=f,pin=True)
                special.append(data)
                assert edges == {word():v,z:z,(vp if f else v):yp}
            block.add(change(*special))
            for f in (0,1):
                row = []
                for e in (0,1):
                    data,edges = pair(c=c,e=e,f=f)
                    row.append(data)
                    expected = {word():v,z:z}
                    if not e*f:
                        expected[v] = yp if e else y
                    assert edges == expected
                    if f:
                        answers = (set(edges) ^ set(edges.values())) - {word()}
                        assert {t[0] for t in answers} == {c if e else 1-c}
                block.add(change(*row))
        assert block == {(i,0),(i,1),(i,3),(m+j,2)}
        assert not block & seen
        seen.update(block)
    print("width", m, "disjoint blocks", len(seen)//4, "valid descriptions", count)


if __name__ == "__main__":
    for m in range(5, 12):
        check(m)
