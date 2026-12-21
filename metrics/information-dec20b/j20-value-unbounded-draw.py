"""Exact pilot-free conditional likelihood checks under a scaled sensor."""
from fractions import Fraction as F
from itertools import product


def posterior():
    count=0
    for j in range(201):
        for k in (0,2,75,150,1000):
            # repeated small positive contributions test selected extremes
            a=F(1,100)
            b=F(1,200)
            def raw(t):
                return (1+t*a)**j*(1+t*b)**k
            avg=(99+100*raw(1)+raw(10))/200
            linear=j*a+k*b
            rest=raw(1)-1-linear
            assert 2*rest >= linear*(linear-a)
            assert avg >= 1+F(11,20)*linear+rest
            assert raw(1)/2 <= F(13,20)*avg
            count+=1
    return count


def low_rank():
    # Eight letters. Every pair xor is independent uniform even after
    # fixing one site. Take value ten at xor index 0 and one on 1..131.
    n=8
    D=4**n
    rank=1+3*n
    levels=[10]+[1]*131+[0]*124
    mu=F(sum(levels),256)
    assert abs(mu-F(11,20))<=F(1,200)
    assert abs(mu-F(11,20))+10*F(rank,D)<=F(1,100)
    # Retention 1/10 replaces 100/n at this test size.
    # Pair xors then have retention 1/100.
    law=list(map(F,levels))
    for j in range(0,8,2):
        law=[z/100+F(99,400)*sum(law[i^(t<<j)] for t in range(4))
             for i,z in enumerate(law)]
    assert sum(law)==sum(levels)
    # Change only the zero word. Track noisy column T and T times
    # the low degree projection, summing by xor index and distance.
    table={}
    for y in product(range(4),repeat=n):
        k=sum(x!=0 for x in y)
        idx=sum((y[i]^y[i+1])<<i for i in range(0,n,2))
        table[k,idx]=table.get((k,idx),0)+1
    masses=[F(0)]*3
    base=[]
    for (k,idx),cnt in table.items():
        T=F(13,40)**(n-k)*F(9,40)**k
        L=F(10+3*n-4*k,10*D)
        masses[0]+=cnt*T
        masses[1]+=cnt*L
        masses[2]+=cnt*L**2
        actual=1+F(3,2)*(law[idx]-mu)
        zero=actual-15*(T-L)
        assert F(3,2)*T/zero <= F(1,100)
        base.append((actual,zero,T,L,cnt))
    assert masses[:2]==[1,1] and masses[2]<=F(rank,D)
    for t in (0,1,10):
        total=0
        for actual,zero,T,L,cnt in base:
            h=zero+F(3,2)*t*T
            assert h>=F(4,25)
            total+=actual*L/h*cnt
        # The proof uses absolute O(rank/D) with a larger constant.
        assert abs(total-1)<=200*F(rank,D)
        assert sum(cnt*(zero+F(3,2)*t*(T-L))
                   for _,zero,T,L,cnt in base)==D
    return D,len(table)


if __name__=="__main__":
    print("posterior controls",posterior())
    print("words and distance/xor groups",low_rank())
    assert F(99,200)+F(1,2)+F(1,200)==1
    assert F(1,2)+F(10,200)==F(11,20)
    assert F(1,2)+F(100,200)==1
    assert F(13,20)*F(50,49)<F(2,3)
    assert F(83,100)-F(2,3)>F(1,8)
