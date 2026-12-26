"""Local switch outside an unchanged clique, and the full-star price bound."""
from fractions import Fraction as F
from math import comb
from incidence import ratio

def switches():
    # Vertices 0 through 8 are disjoint from the common clique.
    x={(0,1),(2,3)}
    y={(0,2),(1,3)}
    degrees=lambda graph:[sum(i in e for e in graph) for i in range(9)]
    assert degrees(x)==degrees(y)
    pref=[(0,1)]+[(0,j) for j in range(4,8)]
    cnt=0
    for v in (4096,4097,12288,12289):
        n=comb(v,2)
        k=(v+1)//2
        assert v-k>=9
        for w in ((n+2)//3,n//2+1,3*n//5,2*n//3):
            # Hold all four switch positions and the five absences fixed.
            assert comb(k,2)+2<=w<=n-7
        for i in range(len(pref)+1):
            for G in (x,y):
                d=sum(e not in G for e in pref[:i])
                assert (16*ratio(v,k,d)>=1)==(i<5 or G==x)
                cnt+=1
    print("equal degree switches, incidence checks",4,cnt)

def cost():
    cnt=0
    for v in range(16,4100):
        n=comb(v,2)
        k=(v+1)//2
        for w in ((n+1)//2,n//2+1,3*n//5,2*n//3):
            delta=F(w,n)-F(1,2)
            J=2*w-v*(k-1)
            assert J==v*(v-1)*delta+(v//2 if v%2==0 else 0)
            assert abs(F(J//(k-1),v-1)-2*delta)<=F(3,v)
            cnt+=1
    print("full-star fraction corrections",cnt)

if __name__=="__main__":
    switches()
    cost()
