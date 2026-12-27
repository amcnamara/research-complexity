"""Trace the four shear paths for every retained crossing.

For each case use the two edge sets of grid.md and count port-level
edges. Paths must be internally disjoint and avoid every crossing.
"""
from itertools import product

def check(q,d):
    m = q//d
    l = m//16
    assert q >= d*d and l > 0
    line = lambda i: i*q//m
    chosen = lambda i: line(i*m//l+3)
    control = lambda i: line(i*m//l)
    lines = {line(i) for i in range(m)}
    positions = {chosen(i) for i in range(l)}
    assert len(positions) == l and positions <= lines
    seen = set()
    touched = set()
    count = bad = longest = 0

    def visit(a,b,kind,plus):
        nonlocal count, longest
        start, level = chosen(a), chosen(b)
        target = chosen(a+2*b+plus)
        assert chosen(a+2*b) <= start+2*level < chosen(a+2*b+1)
        pos = start
        def vertex(x,j):
            return (level,x%q,j+2) if kind else (x%q,level,j)
        path = [vertex(pos,plus)]
        while True:
            image = pos+2*level+plus
            path.append(vertex(image,4+plus))
            if image == target:
                break
            path.append(vertex(image,5-plus))
            pos = image-2*level-(1-plus)
            path.append(vertex(pos,1-plus))
            path.append(vertex(pos,plus))
            assert len(path) <= 16*q
        assert path[-1] == vertex(target,4+plus)
        for p in path[0],path[-1]:
            assert p not in touched and p[0] in positions and p[1] in positions
            touched.add(p)
        for p in path[1:-1]:
            assert p not in seen and not (p[0] in positions and p[1] in positions)
            seen.add(p)
        for (x,y,u),(z,w,v) in zip(path,path[1:]):
            assert x in lines or y in lines
            if x == z and y == w and abs(u-v) == 1:
                # Test exact spare edges of grid.md.
                assert not (x in lines and y not in lines and min(u,v)==4)
                assert not (y in lines and x not in lines and min(u,v)==6)
            else:
                if u > v:
                    x,y,u,z,w,v = z,w,v,x,y,u
                assert v == u+4
                if kind:
                    assert x in lines and x == z and (y+2*x+u-2)%q == w
                else:
                    assert y in lines and y == w and (x+2*y+u)%q == z
        count += 1
        longest = max(longest,len(path)-1)

    for a,b in product(range(l),repeat=2):
        if not control(a+2*b) <= control(a)+2*control(b) < control(a+2*b+1):
            bad += 1
        for kind,plus in product(range(2),repeat=2):
            visit(a,b,kind,plus)
    assert count == 4*l*l and len(touched) == 8*l*l
    print(q,d,m,l,count,len(seen),longest,bad)
    return bad

print('q d m side paths interiors max_edges unshifted_failures')
assert sum(check(q,d) for d,q in [(9,144),(9,289),(9,295),(9,448),(10,503),
                                 (11,707),(12,963),(13,1471)]) > 0
