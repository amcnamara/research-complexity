"""Exact geometry tests for the two-batch proof. Standard library only."""

from fractions import Fraction
from itertools import combinations, product
from math import factorial
from random import Random


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def cor(x):
    return tuple(x)+tuple(a*b for a,b in combinations(x,2))


def twice_read(unknowns):
    # Scale an invertible joint reading once. The inverse itself need
    # not be integral, and different blocks must get the same scale.
    n = len(unknowns)
    a = [[Fraction(x) for x in row]+[Fraction(i == j) for j in range(n)]
         for i,row in enumerate(unknowns)]
    det = Fraction(1)
    for i in range(n):
        p = next(j for j in range(i,n) if a[j][i])
        if i != p:
            a[i],a[p] = a[p],a[i]
            det = -det
        key = a[i][i]
        det *= key
        a[i] = [x/key for x in a[i]]
        for j in range(n):
            if i != j and a[j][i]:
                m = a[j][i]
                a[j] = [x-m*y for x,y in zip(a[j],a[i])]
    assert det.denominator == 1
    scale = abs(int(det))
    inv = [[x*scale for x in row[n:]] for row in a]
    assert all(x.denominator == 1 for row in inv for x in row)
    inv = [[int(x) for x in row] for row in inv]
    assert all(dot(row,col) == scale*(i == j) for i,row in enumerate(unknowns)
               for j,col in enumerate(zip(*inv)))
    height = max(abs(x) for row in unknowns for x in row)
    assert max(scale,max(abs(x) for row in inv for x in row)) <= factorial(n)*height**n
    return scale,inv


def data_readings():
    # Eight buckets of size two. Each of three blocks uses a different
    # transversal, with overlapping physical prices between blocks.
    edges = list(combinations(range(16),2))
    blocks = []
    for mask in ([0]*8,[1]*8,[0,1]*4):
        active = [2*i+b for i,b in enumerate(mask)]
        blocks.append([active[i:i+2] for i in range(0,8,2)])
    rows = []
    for groups in blocks:
        inside = [set(combinations(g,2)) for g in groups]
        between = [set(product(g,h)) for g,h in combinations(groups,2)]
        rows.extend([[int(edge in subset) for edge in edges] for subset in inside+between])
    assert len(rows) == 30
    assert max(map(sum,zip(*rows))) >= 2
    # Raw data-pair coefficients are a dense function of 30 free
    # parameters. The first 30 rows of this embedding are the identity.
    rng = Random(20261230)
    lift = [[int(i==j) if i<30 else rng.choice((-1,0,1))
             for j in range(30)] for i in range(len(edges))]
    h = [[dot(row,col) for col in zip(*lift)] for row in rows]
    scale,inv = twice_read(h)
    assert scale > 1
    section = [[dot(row,col) for col in zip(*inv)] for row in lift]
    for col in zip(*section):
        assert all(col[i] == dot(row,col[:30]) for i,row in enumerate(lift))
    for i,row in enumerate(rows):
        assert [dot(row,col) for col in zip(*section)] == [scale*(i == j) for j in range(30)]
    # Test all generator identities in all 30 independent input directions.
    for i,groups in enumerate(blocks):
        for x in product(range(2),repeat=4):
            raw = [0]*16
            for bit,g in zip(x,groups):
                for v in g:
                    raw[v] = bit
            f = [raw[j]*raw[k] for j,k in edges]
            values = [dot(f,col) for col in zip(*section)]
            assert values == [0]*(10*i)+[scale*c for c in cor(x)]+[0]*(10*(2-i))
    print("90 first rows, 30 independent readings, scale",scale,"and 1440 generator values")
    return scale,section,rows


def between(a,values):
    # Register in block a duplicates retained bit a. A negative
    # discrepancy square has zero maximum, the same in every block.
    x,y,z,p,q,r = values
    square = [0]*10
    square[a] = square[3] = -1
    pair = list(combinations(range(4),2)).index((a,3))
    square[4+pair] = 2
    return [v+4096*u for v,u in zip((x,y,z,0,p,q,0,r,0,0),square)]


def stress():
    scale,section,readings = data_readings()
    checked = 0
    for first_reply in (-1,1):
        # Two separate tests use different constant offsets in the
        # first answer. Every point of a test has the same first reply.
        a,b = (2,-3) if first_reply == 1 else (-1,4)
        transcript = None
        for v in product(range(-2,3),repeat=3):
            tail = (0,v[0],v[1],0,0,v[2])
            # The two reading rows at each position are a*X-Y, b*Y-Z.
            # Every nonzero kernel direction moves each of the three blocks.
            wanted = [[100*int(i==0 and j==0)+factor*x for j,x in enumerate(tail)]
                      for i,factor in enumerate((1,a,a*b))]
            price = [between(i,row) for i,row in enumerate(wanted)]
            flat = sum(price,[])
            raw = [dot(row,flat) for row in section]
            assert all(dot(row,raw)==scale*z for row,z in zip(readings,flat))
            # A signed bypass of an intermediate maximum with a real bias.
            slot = Fraction(2,7)-price[0][0]+price[1][0]
            assert slot > 0
            gate = max(0,slot)
            second = [(a*x-y,b*y-z) for x,y,z in zip(*wanted)]
            first_row = (a-1)*wanted[0][0] + 4096 + Fraction(2,7) - gate
            assert first_row == second[0][0]
            second[0] = first_row, second[0][1]
            if transcript is None:
                transcript = second
            assert second == transcript
            for i,row in enumerate(price):
                for x in product(range(2),repeat=4):
                    amt = dot(row,cor(x))
                    if x[i] != x[3]:
                        assert amt < 0
                    else:
                        assert amt == dot(wanted[i],cor(x[:3]))
                        if i == 0 and x[0]:
                            assert amt == 100+dot(v,cor(x[1:3])) and amt > 90
                        else:
                            assert amt < 90
                    checked += 1
    print(checked,"tied or excluded values through two coupled second batches")


def parameters():
    D = lambda k: k*(k+1)//2
    M = lambda k: 256*k*(8*k-1).bit_length()
    ceil = lambda p,q: (p+q-1)//q
    for e in (120,140,160):
        n = 1 << e
        N = n-e**2
        r,t,m = (1 << (e-h) for h in (18,52,74))
        s = t-e**3
        j = ceil(D(N),D(t))
        u = 6*(e-18)*r+j
        assert N-u >= r
        A = N*(u+1)+ceil((1+64*M(t))*N**2,r)
        need = D(n)-D(N)+A+j*(D(t)-D(s)+2*s+16*(s-1)*M(m))
        assert need*5 < D(n) and m-e**4 > e**2
        print("log2 n",e,"minimum deficit in parts per million",ceil(need*10**6,D(n)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    stress()
    parameters()
