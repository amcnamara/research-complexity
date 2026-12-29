"""Two independent injective name lists and the shared bank in the printed fixture."""
from itertools import permutations, product

import controls as c

start, root = 2208, 2214
rows = [c.at(i, 2) for i in range(8,12)]
bank = list(range(start, start+4))
aliases = list(range(c.roots+134,c.roots+138))

def extension(m, enable):
    # Reassign four entire spare anchor pairs.
    for j in range(start-1, root+1):
        assert m[0][j]==m[1][j]
        assert start-1<=m[0][j][0]<m[0][j][1]<=root
    spare=iter(range(c.zero0+870,c.zero0+900))
    c.both(m,start-1,next(spare),next(spare),c.XOR)
    for j,t in zip(bank,aliases):
        c.put(m,c.S,j,t,j if enable else next(spare),c.AND)
        c.put(m,c.P,j,j,next(spare),c.XOR)
    for k,j in enumerate(range(start+4,root+1)):
        if enable:
            a,b=rows[2*k:2*k+2] if k<2 else (root-2,root-1)
        else:
            a,b=next(spare),next(spare)
        c.put(m,c.S,j,a,b,c.XOR if k<2 else "0111")
        c.put(m,c.P,j,j,next(spare),c.XOR)
    if enable:
        c.put(m,c.S,c.F,root,next(spare),c.XOR)
    return m

def batch(h,col,left,right):
    m=extension(c.new(),True)
    for k,i in enumerate(rows):
        addr=start+(right if k%2 else left)[k//2]
        a,b=(c.low_t,addr) if col else (addr,2220)
        c.put(m,h,i,a,b,c.DIFF)
        c.put(m,1-h,i,i,2222,c.DIFF)
        # Replace two references to each selected position.
        # In this small layer they share one spare destination per position.
        for g in (c.S,c.P):
            j=i+c.size
            c.put(m,g,j,i+4,j+c.size,c.DIFF)
    return m

def tests():
    disabled=extension(c.new(),False)
    c.tables=[[r[2] for r in line] for line in disabled]
    c.check(disabled,[],3)
    c.check(extension(c.compare([(c.at(8,1),0,0,1),(c.at(9,3),1,1,2)],(0,0)),False),[],1)
    pool=list(permutations(range(4),2))
    count=empty=edges=0
    # All 144 mixtures in one direction, plus both maps and columns on a subfamily.
    for h,col in product((0,1), repeat=2):
        sample=pool if (h,col)==(0,0) else pool[:4]
        for left,right in product(sample,repeat=2):
            m=batch(h,col,left,right)
            passing={bits for bits in product(range(2),repeat=4)
                     if any(bits[a]!=bits[b] for a,b in zip(left,right))}
            actual,loads=c.check(m,[(c.P,i) for i in bank],1+2*len(passing))
            assert {tuple(x[i] for i in bank) for x,y in actual}==passing
            assert all(loads[i]<=4 for i in bank)
            for x,y in actual:
                assert all(x[i]==y[i]==(x[start+(right if k%2 else left)[k//2]]^col)
                           for k,i in enumerate(rows))
            count+=1
            empty+=not passing
            edges+=1+len(actual)
    print(count,"mixed or diagonal prints,",empty,"empty comparisons,",edges,"edges")

if __name__=="__main__":
    tests()
