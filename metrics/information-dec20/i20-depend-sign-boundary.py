from fractions import Fraction as F
from itertools import product
from math import prod

def verify():
    a,b=F(5,4),2
    count=0
    signs=set()
    for e,delta,r,m,mask in product(range(-4,5),range(2),range(5),range(5),range(16)):
        # e is the even cap, delta is the odd increase.
        # Two best centers at match counts r,m before replacing a site.
        k=max(r,m)
        lo=min(k,e)
        w=[a]*4+[b**(min(k+((mask>>t)&1),e+delta)-lo) for t in range(4)]
        assert set(w)<={a,1,2}
        assert min(w)/sum(w)>=F(1,13)
        ratio=prod(w[:4])/prod(w[4:])
        assert ratio>=F(625,512) or ratio<=F(625,1024)
        signs.add(ratio)
        count+=1
    assert len(signs)==5
    for t in range(4):
        odds=[b if i==t else 1 for i in range(4)]
        assert a**4/prod(odds)==F(625,512)
        for i in range(4):
            assert a**3*odds[i]/prod(odds)==(F(125,64) if i==t else F(125,128))
    assert 2**2 > a**5
    assert (F(3)+b)/4==a
    assert (a+b)/10 == F(13,40) and F(128,125)**4 < 2
    assert F(13,40) > F(1,4)
    a=F(17,10)
    assert a**4>8 and a**9<128
    f=[0,0,2,2]
    for g,num in [([0,2,2,3],262),([2,2,0,3],220)]:
        assert sum(2**j for j in g)==a*sum(2**i for i in f)==17
        assert sum(f)-sum(g)==-3
        assert sum((a*2**x +2**y)*(y-x) for x,y in zip(f,g))*10==num
    assert 3*F(3,4)-3+F(262,340)>0>3*F(7,9)-3+F(220,340)
    return count,sorted(signs)


if __name__=='__main__':
    print(verify())
