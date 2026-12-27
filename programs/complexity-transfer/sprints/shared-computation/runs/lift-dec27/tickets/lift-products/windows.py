"""Integer checks of the constant-size windows on nonzero residue cells.

Use intervals for grid segments as in WIDTH. The offset separation
inequalities for unit-path interiors are in Stars.lean.
"""
from collections import defaultdict
from itertools import product

def check(p,m,factor,extra):
    w = 100000*m**3
    q = factor*w*p+extra
    assert q >= 4*w*p
    cells = set(product(range(p), repeat=2))-{(0,0)}
    n = 16*m**3-12*m
    h = 24*m**3-20*m
    direct = defaultdict(list)
    adjacency = defaultdict(set)
    def loc(a,i,j=0):
        return -(-(a*q*1000*m+p*w*(i*m+j))//(p*1000*m))

    def offset(x,a):
        assert 0 <= x < q and x*p//q == a
        u = x*p-a*q
        assert 10*u >= p*w and 10*u <= 4*p*w
        return u

    def move(x,y,vertical,side):
        return (x,(y+2*x)%side) if vertical else ((x+2*y)%side,y)

    for cell in cells:
        a,b = cell
        for vertical in (0,1):
            target = move(a,b,vertical,p)
            assert target in cells
            adjacency[cell].add(target)
            adjacency[target].add(cell)
            for j in range(m):
                x,y = ((loc(a,110),loc(b,145,j)) if vertical
                       else (loc(a,120),loc(b,120,j)))
                xx,yy = move(x,y,vertical,q)
                direct[cell].append((y,x))
                direct[target].append((yy,xx))
    start = next(iter(cells))
    reached, stack = {start}, [start]
    while stack:
        for v in adjacency[stack.pop()] - reached:
            reached.add(v)
            stack.append(v)
    assert reached == cells
    for cell in cells:
        a,b = cell
        ends = direct[cell]
        assert len(ends) == 4*m == len(set(ends))
        for y,x in ends:
            offset(x,a)
            assert 100*offset(y,b) > 11*w*p
        left = sorted((y,x) for y,x in ends if x < loc(a,130))
        right = sorted(((y,x) for y,x in ends if x >= loc(a,350)),reverse=True)
        assert len(left) == 3*m and len(right) == m
        assert len({y for y,_ in left}) == 3*m
        assert len({y for y,_ in right}) == m
        # Distinct columns. Each turn crosses only earlier-ending columns.
        low, first = loc(b,104),loc(a,150)
        high = low+h
        assert 1000*offset(high,b) < 106*w*p
        assert 100*offset(first+n-1,a) < 16*w*p
        turns = []
        for i,end in enumerate(left+[None]*(n-4*m)+right):
            if end:
                y,x = end
                col = first+i
                assert y > high and (x < first or x >= first+n)
                turns.append((col,y,x))
        for col,y,x in turns:
            for other,yy,_ in turns:
                assert other == col or yy < y or not min(col,x) <= other <= max(col,x)
        # All possible endpoints of every local segment. The intervening
        # image window is disjoint from all rails by the same bounds.
        dest = move(a,b,False,p)
        for y in range(low,high):
            x0 = (first+2*y)%q
            x1 = (first+n-1+2*y)%q
            assert x1-x0 == n-1
            assert 1000*offset(x0,dest[0]) >= 358*w*p
            assert 1000*offset(x1,dest[0]) < 372*w*p
    # Uniform edge-count upper bound before reaching the port graph.
    fine = 2*(n+4*m+h)*w + 2*h + 2*m
    assert fine <= 256*m**3*w
    print(p,m,q,len(cells),4*m*len(cells),h*len(cells),fine)

print('p M q cells ends internal_rows per_cell_bound')
for case in [(3,2,4,0),(5,2,4,1),(5,2,20,7),(7,3,5,13),(11,2,12,4)]:
    check(*case)
