"""Two local repairs using real old names. The 16-row probe tests confinement only."""
from itertools import product
from random import Random
import controls as c

# Nonidentity matchings among ordinary positions of consecutive layers.
def matched(m):
    for layer in range(c.layers-1):
        for k in range(8):
            i=c.at(8+k,layer)
            j=c.at(8+(3*k+layer+1)%8,layer+1)
            for h in (c.S,c.P):
                c.put(m,h,i,m[h][i][0],j,c.DIFF)
                c.put(m,h,j,i,m[h][j][1],c.DIFF)

def plant(m,i,h,p,corner,step):
    j=m[h][i][1]
    assert m[1-h][j][0]==i and j!=i+c.size
    low=i//c.size*c.size-c.size
    high=j//c.size*c.size+c.size
    c.put(m,h,i,low+(4 if p else corner),j,c.DIFF)
    c.put(m,1-h,j,i,high+(4+corner if p else 0),c.DIFF)
    # Use the two free names in the extra incidence for repairs.
    c.put(m,1-h,i,low+4*p,j^int(step>=1),c.DIFF)
    c.put(m,h,j,i^int(step>=2),high+4*p,c.DIFF)
    # Decode only from actual printed arguments.
    s=(m[1-h][j][1] if p else m[h][i][0])%4
    x=(m[1-h][i][1]^j)&1
    y=(m[h][j][0]^i)&1
    return (h,i),(s,x,y)

def probe(first,second):
    # Two four-bit names and XOR in every record. Each arithmetic mask
    # below uses disjoint variable bits within each word.
    a=[0]*16
    for root,start,(s,x,y) in [(2,6,first),(4,8,second)]:
        a[root]=8+s
        a[root+1]=root
        a[start]=root^(9*x)
        a[start+1]=root^8^(8*x)^((6-root)*y)
    table=[(v,15,c.XOR) for v in a]
    assert all(0<=u<v<16 for u,v,_ in table)
    return table

def clean(table,root):
    return all({a,b}.isdisjoint({root,root+1}) for row,(a,b,_) in enumerate(table)
               if row not in (root,root+1))

def tests():
    prints=0
    for p,q in product((0,1),repeat=2):
        done={}
        for a,b in product((0,1,3),repeat=2):
            for step in range(3):
                m=c.new(True)
                matched(m)
                i,u=plant(m,c.at(8,1),c.S,p,a,step)
                j,v=plant(m,c.at(11,3),c.P,q,b,step)
                passed={r for r in (0,1) if all(not k or r==int(k==3) for k in (a,b))}
                actual,_=c.check(m,[i,j],1+2*len(passed))
                assert {x[c.R] for x,y in actual}==passed
                assert all(x[i[1]]==y[i[1]]==p and x[j[1]]==y[j[1]]==q for x,y in actual)
                prints+=1
                table=probe(u,v)
                for root,start in ((2,6),(4,8)):
                    assert clean(table,root)==(step==2)
                    hits=[row for row in (start,start+1) if table[row][0]==root]
                    assert hits==([start+step] if step<2 else [])
                if step==2:
                    done[a,b]=table
        for (a,b),(x,y) in product(done,repeat=2):
            changed={row for row in range(16) if done[a,b][row]!=done[x,y][row]}
            assert changed==({2} if a!=x else set()) | ({4} if b!=y else set())
    print(prints,"permuted old prints checked, both hits handed to a second field and cleared")

def cubes():
    rand=Random(8)
    other=c.ordinary[8:-16]
    moving=c.ordinary[-16:]
    def sample(choice):
        flips={(j,h,k) for j,h,k in product(range(16),range(2),range(2)) if choice()}
        m=c.moving(flips)
        for i in other:
            for h in (c.S,c.P):
                a,b,_=m[h][i]
                c.put(m,h,i,a^choice(),b^choice(),c.DIFF)
        return m
    seen=0
    for choice in [lambda:0, lambda:1]+[lambda:rand.randrange(2)]*12:
        m=sample(choice)
        actual,_=c.check(m,[],3)
        for x,y in actual:
            assert not any(x[i] or y[i] for i in c.ordinary[:-16])
            for i in moving:
                h=c.S if x[c.Q] else c.P
                a,b,_=m[h][i]
                bit=int((a%16).bit_count()%2==1 and (b%16).bit_count()%2==1)
                assert (y if h==c.S else x)[i]==bit
        seen+=1
    # A batch in the second layer. Any one low digit moves one endpoint.
    picks=c.ordinary[8:12]
    m=c.new()
    for j,i in enumerate(picks):
        code=2*j
        code+=1-code.bit_count()%2
        c.both(m,i,c.move_a+code,c.move_b+code,c.DIFF)
        c.both(m,i+c.size,i+4,i+2*c.size,c.DIFF)
    ref,_=c.check(m,[],3)
    for i,h,k,d in product(picks,(c.S,c.P),(0,1),range(4)):
        mm=[line.copy() for line in m]
        a,b,_=m[h][i]
        c.put(mm,h,i,a^(1<<d if k==0 else 0),b^(1<<d if k==1 else 0),c.DIFF)
        got,_=c.check(mm,[],3)
        assert len(got&ref)==1
        (x,y),=(got-ref)
        (u,v),=(ref-got)
        assert sum(z!=w for z,w in zip(x+y,u+v))==1
        assert (x if h==c.P else y)[i]==0 and (u if h==c.P else v)[i]==1
    print(seen,"settings of",4*(len(other)+len(moving)),"independent positions and 64 batch moves")

if __name__=="__main__":
    tests()
    cubes()
