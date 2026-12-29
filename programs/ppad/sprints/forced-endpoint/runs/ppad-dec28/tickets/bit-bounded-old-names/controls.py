"""Synthetic printed controls only. Enumerate the free values of the listed templates."""
from collections import Counter
from itertools import product
from math import ceil, log2

Q,T,B,R,F = range(5)
AND,XOR,DIFF,IMP = "0001","0110","0010","1101"
S,P = 0,1
size, layers = 16, 6
base = 16
data = range(base, base+layers*size)
ordinary = [i for i in data if i%size >= 8]
tail = base+layers*size
cmp_bank, move_a, move_b = [tail+size*i for i in (1,2,3)]
# The guard and reserved comparison slots flanking the comparison bank.
low_t,low_z,high_t,high_z = 5,6,tail+4*size,tail+4*size+1
zero0 = tail+5*size
# Allocate a supply of anchor pairs and XOR trees.
roots = zero0+1024
width = roots+1024
allbits = range(width)
namebits = ceil(log2(width))
first, last = ordinary[0],ordinary[-1]
def blank():
    return [[None]*width for _ in range(2)]
def put(mm,h,i,x,y,op):
    assert x!=y and min(x,y)>=0 and max(x,y)<width
    if x>y:
        x,y=y,x
        op=op[0]+op[2]+op[1]+op[3]
    mm[h][i]=(x,y,op)
def both(mm,i,x,y,op):
    for h in (S,P):
        put(mm,h,i,x,y,op)
def at(i,layer):
    return base+size*layer+i

def fixture():
    m=blank()
    for i in range(zero0,roots,2):
        for j in (i,i+1):
            both(m,j,i,i+1,XOR)
    spare=iter(range(zero0,roots))
    fresh=iter(range(roots,width))
    def z():
        return next(spare)
    def copied(p,d):
        both(m,d,p,z(),XOR)
    put(m,S,Q,T,Q,DIFF)
    put(m,P,Q,T,B,AND)
    put(m,S,T,T,z(),XOR)
    put(m,P,T,T,F,AND)
    put(m,S,B,T,Q,IMP)
    put(m,P,B,z(),z(),XOR)
    put(m,S,R,T,R,AND)
    put(m,P,R,R,z(),XOR)
    put(m,P,F,F,z(),XOR)
    # One root read in each list, then binary duplication.
    def distribute(start,depth):
        result=[next(fresh)]
        copied(start,result[0])
        for _ in range(depth):
            children=[]
            for i in result:
                for _ in range(2):
                    j=next(fresh)
                    children.append(j)
                    copied(i,j)
            result=children
        return iter(result)
    tag=distribute(T,7)
    wit=distribute(R,5)
    red=next(fresh)
    both(m,red,next(tag),Q,DIFF)
    # Root copy, four levels, and final copy have even total length.
    pulse=distribute(red,4)
    put(m,S,F,next(tag),z(),XOR)
    for i in (low_t,high_t):
        copied(next(tag),i)
    for i in data:
        c=i%size
        if c>=8:
            both(m,i,i-size,i+size,DIFF)
        elif c in (1,7):
            both(m,i,next(tag),next(wit),AND)
        elif c in (3,5):
            both(m,i,next(tag),next(wit),DIFF)
        elif c in (2,4):
            copied(next(tag),i)
        # 0 and 6 are filled as zeros.
    for j in range(size):
        if j.bit_count()%2:
            copied(next(tag),cmp_bank+j)
            copied(next(pulse),move_a+j)
            both(m,move_b+j,z(),z(),XOR)
        else:
            copied(next(pulse),move_b+j)
            both(m,move_a+j,z(),z(),XOR)
    # Real anchor pairs at every unused coordinate.
    free=[i for i in allbits if m[S][i] is None]
    assert all(m[P][i] is None for i in free)
    if len(free)%2:
        both(m,free.pop(),z(),z(),XOR)
    for a,b in zip(free[::2],free[1::2]):
        for i in (a,b):
            both(m,i,a,b,XOR)
    return m

default=fixture()
tables=[[rec[2] for rec in line] for line in default]
def new(choose=False):
    m=[line.copy() for line in default]
    if not choose:
        put(m,S,R,T,zero0+1010,AND)
    return m
def describe(m):
    def record(x,y,op):
        return f"{x:0{namebits}b}{y:0{namebits}b}{op}"
    return ''.join(record(*rec) for line in m for rec in line)

def check(m,guesses,expected):
    # A second representation of the instance is its entire binary print.
    text=describe(m)
    stride=2*namebits+4
    assert len(text)==2*width*stride
    loads=Counter()
    parsed=blank()
    for h in (S,P):
        for i in allbits:
            j=(h*width+i)*stride
            x,y,op=int(text[j:j+namebits],2),int(text[j+namebits:j+2*namebits],2),text[j+2*namebits:j+stride]
            assert x<y<width and op==tables[h][i]
            assert op[:2]!=op[2:] and op[::2]!=op[1::2]
            parsed[h][i]=(x,y,tuple(map(int,op)))
            loads.update((x,y))
    assert max(loads.values())<=8 and loads[T]==8 and loads.total()==4*width
    def apply(h,v):
        return tuple(bits[2*v[a]+v[b]] for a,b,bits in parsed[h])
    zero=(0,)*width
    assert apply(P,zero)==zero and apply(S,zero)!=zero and apply(P,apply(S,zero))==zero
    # X is the departure. Y is the arrival. Two XOR anchors force both zeros.
    fixed=set()
    for i in allbits:
        a,b,op=m[S][i]
        if op==XOR and i in (a,b) and all(m[h][k]==(a,b,op) for h in (S,P) for k in (a,b)):
            fixed.update((a,b))
    # A whole ordinary row is zero when its positive argument is forced zero.
    # Process layers in increasing order. This uses only the printed arguments.
    zeros={(h,i) for h in (S,P) for i in fixed}
    for i in ordinary:
        for h in (S,P):
            a,b,op=m[h][i]
            # A positive link back through a negative input is always zero.
            _,back,other=m[1-h][a]
            if op==DIFF and ((1-h,a) in zeros or (other==DIFF and back==i)):
                zeros.add((h,i))
    free=sorted({(P,Q),(P,T),(P,R),*guesses})
    todo=[(h,i) for h in (S,P) for i in allbits if (h,i) not in zeros and (h,i) not in free]
    # The order is determined by names alone. Check every equation afterwards.
    known=zeros.union(free)
    order=[]
    while todo:
        later=[]
        for h,i in todo:
            a,b,op=parsed[h][i]
            if (1-h,a) in known and (1-h,b) in known:
                order.append((h,i,a,b,op))
                known.add((h,i))
            else:
                later.append((h,i))
        assert len(later)<len(todo), later[:12]
        todo=later
    got=set()
    for assignment in product((0,1),repeat=len(free)):
        v=[[0]*width for _ in range(2)]
        for (h,i),b in zip(free,assignment):
            v[h][i]=b
        for h,i,a,b,op in order:
            v[h][i]=op[2*v[1-h][a]+v[1-h][b]]
        x,y=tuple(v[P]),tuple(v[S])
        if y==apply(S,x) and x==apply(P,y):
            got.add((x,y))
    assert len(got)==expected and (zero,apply(S,zero)) in got
    other=got-{(zero,apply(S,zero))}
    assert {x for x,y in other if x[Q]}=={y for x,y in other if y[Q]}
    assert all(x[Q]!=y[Q] for x,y in other)
    return other,loads

def compare(picks,values):
    m=new()
    used=[i for i,h,c,d in picks]
    put(m,S,F,*used,XOR)
    for (i,h,c,d),val in zip(picks,values):
        j=cmp_bank+(0 if not c else (1 << ((d+1)%4)))+(val<<d)
        x,y=(low_t,j) if c else (j,high_z)
        put(m,h,i,x,y,DIFF)
        put(m,1-h,i,i,high_z,DIFF)
    for h in (S,P):
        for j in ordinary:
            x,y,op=m[h][j]
            if j not in used and x in used:
                put(m,h,j,(x//size)*size+15,y,op)
    return m

def arm(m,i,h,p,c):
    j=i+size
    # 0 idle, 1 require zero, 3 require one. Upper uses a complemented square.
    a=4 if p else c
    b=4+c if p else 0
    put(m,h,i,(i//size-1)*size+a,j,DIFF)
    put(m,1-h,j,i,(j//size+1)*size+b,DIFF)
    put(m,1-h,i,(i//size-1)*size+(4 if p else 0),j,DIFF)
    put(m,h,j,i,(j//size+1)*size+(4 if p else 0),DIFF)
    return [(h,i),(1-h,j),(1-h,i),(h,j)]

def moving(flips):
    m=new()
    chosen=ordinary[-16:]
    for u,i in enumerate(chosen):
        for h in (S,P):
            a=2*(u//4)
            a+=1-(a.bit_count()%2)
            put(m,h,i,move_a+(a^int((u,h,0) in flips)),move_b+(a^int((u,h,1) in flips)),DIFF)
    return m

def tests():
    counts=Counter()
    for h,c,g,e,d in product(range(2),range(2),range(2),range(2),range(4)):
        picks=[(at(8,1),h,c,d),(at(9,3),g,e,3-d)]
        pp=[]
        for values in product((0,1),repeat=2):
            m=compare(picks,values)
            edges,_=check(m,[],1 if values[0]==values[1] else 3)
            assert all((x[picks[0][0]],x[picks[1][0]])==values for x,y in edges)
            pp.append(describe(m))
            counts["comparisons"]+=1
        assert sum(a!=b for a,b in zip(pp[0],pp[3]))==2
    for h,g,p,b in product(range(2),repeat=4):
        for c,d in product([0,1,3],repeat=2):
            m=new(True)
            free=arm(m,at(8,1),h,p,c)+arm(m,at(10,3),g,b,d)
            # A legal sparse deflection in both maps.
            for side in (S,P):
                j=at(14,2)
                put(m,side,j,j-size+1,j+size,DIFF)
            passing={r for r in (0,1) if all(not u or r==int(u==3) for u in (c,d))}
            edges,_=check(m,free[::4],1+2*len(passing))
            assert {x[R] for x,y in edges}==passing
            assert all(x[at(8,1)]==p and y[at(10,3)]==b for x,y in edges)
            counts[f"{len(edges)+1} edges"]+=1
    ref,load=check(moving(set()),[],3)
    assert load[move_a+1]==load[move_b+1]==8
    for u,h,c in product(range(16),range(2),range(2)):
        actual,_=check(moving({(u,h,c)}),[],3)
        assert len(ref & actual)==1
        (x,y),=(actual-ref)
        (xx,yy),=(ref-actual)
        assert sum(a!=b for a,b in zip(x+y,xx+yy))==1 and (x if h==P else y)[ordinary[-16:][u]]==0
        counts['single moves']+=1
    print("old width",width,"record bits",2*namebits+4,"name uses",4*width,"tag and both banks bind at eight")
    print(dict(counts))

if __name__=="__main__":
    tests()
