"""Exact rectangle controls for cycles.md."""
from itertools import product
from fractions import Fraction as F

def words(k):
    return list(product((0, 1), repeat=k))

def score(x, y):
    a,b,c,d = (2*z-1 for z in (*x,*y))
    numerator = 2 + a*(c+d) + b*(c-d)
    assert numerator in (0,4)
    return numerator//4

def other(x, y):
    g = score(x,y)-1 + sum(u != v for u,v in zip((*x,*y),(0,1,1,0)))
    assert g >= 0
    return g

def support(n, predicate):
    return sum(1 << i for i in range(n) if predicate(i))

def closed(rows, universe):
    sets = {universe}
    for row in rows:
        sets.update({mask & row for mask in sets})
    for mask in sets:
        if mask:
            selected = [i for i,row in enumerate(rows) if mask & row == mask]
            if selected:
                yield mask, selected

def cycle_count(p, r):
    m = 2*r
    V = list(product(range(p),words(m),words(m)))
    rows, marks = [], []
    for a,b,mode in product(range(r),range(r),words(p)):
        h = t = 0
        for i,(j,x,y) in enumerate(V):
            X, Y = x[2*a:2*a+2], y[2*b:2*b+2]
            if (score if mode[j] else other)(X,Y):
                h |= 1 << i
            if mode[j] and (*X,*Y)==(0,1,1,0):
                t |= 1 << i
        rows.append(h)
        marks.append(t)
    norm = (1 << p)*4**m
    assert sum(t.bit_count() for t in marks)*32 == p*r*r*norm
    count = top = 0
    for mask, indices in closed(rows,(1<<len(V))-1):
        count += 1
        top = max(top, sum((marks[i]&mask).bit_count() for i in indices))
    assert top <= 2*norm
    return count, F(top,norm)

def marked_slot(p):
    V = list(product(range(p), words(2), words(2)))
    count = top = 0
    for e in (0,1):
        rows = [support(len(V), lambda i: (V[i][1][a],V[i][2][b]) ==
                        (mask[V[i][0]],mask[V[i][0]]^e))
                for a,b,mask in product(range(2),range(2),words(p))]
        for mode in words(p):
            allowed = support(len(V),lambda i: (score if mode[V[i][0]] else other)(*V[i][1:]))
            marks = support(len(V), lambda i: mode[V[i][0]] and
                            V[i][1:] == ((0,1),(1,0)))
            for cols, selected in closed(rows,allowed):
                if cols & marks:
                    top = max(top, cols.bit_count()*len(selected))
                    count += 1
    norm = (1 << p) * 16 // 8
    assert 8*top <= 7*norm
    return count, F(top,norm)

def table():
    used = [0,0]
    for x,y in product(words(2),repeat=2):
        for e in (0,1):
            used[e] += int(any((a^b)==e for a,b in product(x,y)))
    assert used == [14,14]
    for side, q in product(range(2),words(2)):
        counts = [sum(u != z for u,z in zip((x,y)[side],q))*sum((y,x)[side])
                  for x,y in product(words(2), repeat=2)]
        assert sum(counts) == 16
    return used

if __name__ == "__main__":
    print("cycle rectangles", [cycle_count(p,r) for p,r in [(2,1),(3,1),(2,2)]])
    print("marked parity rectangles", [marked_slot(p) for p in range(1,5)])
    print("full table rows per parity", table())
