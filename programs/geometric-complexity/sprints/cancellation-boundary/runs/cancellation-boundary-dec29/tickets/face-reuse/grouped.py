"""Check isolated reader axes, common directions, and the polygon control."""
from itertools import product, combinations, permutations
from cycle import Cycle, Face, binary_reading, config


def label(g, f, ones):
    word = []
    leaves = []
    for i in range(g.n):
        x = int(i in ones)
        for _ in range(g.length):
            word.append(x)
            x ^= f[len(word)-1]
        leaves.append(x)
    x,y = g.old_point(word, leaves)
    assert g.verify(x,y)[0] == f
    return x,y


def full(g, new, f, ones):
    x,y = label(g, f, ones)
    mate = {j:1 for j in new.J}
    for b,t,c,z in g.links:
        j,k = g.row(b,t), g.row(c,z)
        mate[j],mate[k] = (b,c) if y[b,t] else (k,j)
    return new.project(binary_reading(new.h,config(new,x,mate)))


def axes():
    g = Cycle(4)
    new = Face(22,range(1,5),{(b,g.row(b,t)) for b in range(1,5) for t in (1,2,3)})
    count = 0
    for f in product((0,1), repeat=g.r):
        zero = full(g,new,f,())
        single = [full(g,new,f,(i,)) for i in range(g.n)]
        for (i,j),(b,t,c) in g.read.items():
            pair = full(g,new,f,(i,j))
            diff = {k:pair[k] + zero[k] - single[i][k] - single[j][k] for k in zero}
            reader = new.take['w',b,g.row(b,t)]
            assert {k for k,d in diff.items() if d} == {reader}
            assert abs(diff[reader]) == 1
            count += 1
    print("isolated axes",count,"coordinates per difference",len(zero))


def placements():
    for n in (4,5,6,8,12,32):
        g = Cycle(n)
        u = g.normal()
        extra = g.m+3*g.r+1
        assert u['y',extra,1] == 1
        for b in range(1,g.r+1):
            c = -u['x',b]
            assert c in {0,1,2}
            j = g.row(b,3)
            correction = {('x',b):2, ('w',b,j):1, ('y',extra,1):2*c}
            assert sum(u[k]*v for k,v in correction.items()) == 0
            for sign in (-1,1):
                diagonal = {('x',b):-sign, ('y',j,b):-sign, ('w',b,j):2*sign}
                assert sum(diagonal.get(k,0)*v for k,v in correction.items()) == 0
        read = [(b,t) for b,t,c in g.read.values()]
        assert all(u['w',b,g.row(b,t)] == 0 for b,t in read)
        assert len(set(read)) == n*(n-1)//2
        assert len(read) - (g.r//2) == n
        possible = list(permutations(range(g.r))) if n == 4 else \
            [tuple((mul*j+shift)%g.r for j in range(g.r))
             for mul in (1,-1) for shift in range(min(g.r,10))]
        for perm in possible:
            indices = [2*perm[b-1]+t-1 for b,t in read]
            # Every member of a group of four has a different coordinate.
            assert len({i//4 for i in indices}) < len(set(indices))
        print("inputs", n, "readers",len(read),"groups",g.r//2,"orders",len(possible))


def polygons():
    for p in (1,2,4,8):
        # Coordinates (i, i^2) after undoing the dyadic scale of that stage.
        vert = {(0,0),(1,1)}
        for j in range(1,p+1):
            m = 2**j
            vert |= {(m-x,m*m-2*m*x+y) for x,y in vert}
            assert vert == {(i,i*i) for i in range(m+1)}
        # Add two arbitrary segment supports, including a noninteger switch.
        values = [max(2*t*x-y for x,y in vert)+max(0,7*t-13)+abs(3*t-17)
                  for t in range(m+1)]
        assert min(a-2*b+c for a,b,c in zip(values,values[1:],values[2:])) >= 2
        print("folds", p, "vertices",len(vert),"disjoint forced intervals",m//2)


if __name__ == "__main__":
    axes()
    placements()
    polygons()
