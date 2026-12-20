"""Exact tests for a positive wire gap under word consistency."""
from fractions import Fraction as F
from itertools import product

A = range(3)
pairs = list(product(A, repeat=2))
C = [tuple(F(v, 3) for v in row) for row in [(0,0,3), (0,2,1), (1,1,1)]]
lottery = [(F(8,9), (0,F(1,4),F(3,4))), (F(1,9), (F(1,2),F(1,2),0))]
alpha = F(1,20000)
eta = F(1,10**7)
beta = F(1,10**12)
e = F(1,2)-F(1,10**5)


def tv(p,q):
    return sum(max(0,a-b) for a,b in zip(p,q))


def table(rows, x, nodes):
    return [rows[x][a]*rows[nodes[a]][b] for a,b in pairs]


def law(x,y,r):
    return [sum(w*((1-r)*v[a]+r*C[x][a])*((1-r)*v[b]+r*C[y][b])
                for w,v in lottery) for a,b in pairs]


def fixed(a,b):
    return {(2,2):0, (1,2):1, (2,1):2}.get((a,b),3)


def adaptive(a,b):
    return (0,1,1,2)[fixed(a,b)]


def classes(rows):
    def hit(x,nodes,i,classifier):
        return sum(p for p,z in zip(table(rows,x,nodes),pairs) if classifier(*z)==i)
    v = [hit(x,(y,)*3,i,fixed) for i,(x,y) in enumerate([(0,0),(1,0),(0,1),(2,2)])]
    w = [hit(x,(z,y,z),i,adaptive) for i,(x,y,z) in enumerate([(0,0,0),(1,0,1),(2,1,2)])]
    return v,w


def check_sampling():
    # Pool 4 distinct physical sites, then follow the node indicated by
    # the first answer. Compare against the direct sum over all 81 words.
    count = 0
    for x in A:
        for nodes in product(A,repeat=3):
            for weight,v in lottery:
                rows = [[(1-alpha)*v[a]+alpha*C[i][a] for a in A] for i in A]
                direct = [F(0)]*9
                for word in product(A,repeat=4):
                    mass = F(1)
                    for i,a in zip((x,*nodes),word):
                        mass *= rows[i][a]
                    direct[3*word[0]+word[1+word[0]]] += weight*mass
                assert direct == [weight*p for p in table(rows,x,nodes)]
                count += 1
    return count


if __name__ == "__main__":
    print("four-node checks",check_sampling())
    center = law(0,0,0)
    assert [36*p for p in center] == [1,1,0,1,3,6,0,6,18]
    m = [sum(center[3*i:3*i+3]) for i in A]
    assert max(tv(m,row) for row in C)==F(7,18)
    dist = [36*tv(center,table(C,x,(y,)*3)) for x,y in pairs]
    assert dist == [18]*4+[17]+[18]*4
    assert classes(C) == ([1]+[F(2,3)]*3,[1,F(8,9),F(2,3)])
    for h in (F(0),eta):
        D = [[(1-h)*p+h/3 for p in row] for row in C]
        v,w = classes(D)
        r = (sum(v)-1)/4-e
        s = (sum(w)-1)/3-e
        high = max(tv(law(x,y,alpha),table(D,x,(y,)*3)) for x,y in pairs)
        assert high < e
        assert r >= F(1,2)-2*eta-e > 0 and r*r > 2*beta
        assert s >= F(14,27)-2*eta-e > 0 and F(2,3)*s*s-2*beta > 2*alpha*2
        print("row noise",h,"fixed upper TV",high,"fixed and adaptive advantages",r,s)
