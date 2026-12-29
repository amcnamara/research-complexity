"""A sufficient ordered record, tested on all inputs of a small model.
Two one-edge components, a pin and three ordinary padding bits.
"""
from itertools import product
from collections import Counter

cost = Counter()


def raw(p,q,u,v,i,k):
    return p | q<<2 | u<<4 | v<<6 | i<<8 | k<<9


def fields(x):
    return x&3, (x>>2)&3, (x>>4)&3, (x>>6)&3, (x>>8)&1, x>>9


def answer(x):
    p,q,u,v,_,_=fields(x)
    return int(bool((p & q) and (u & v)))


def fallback(x):
    return 2*x.bit_count()+answer(x)


D = 26   # even block for 12-bit raw inputs
K = 15*D
base = 2*13*K


def record(x):
    p,q,u,v,pin,pad=fields(x)
    if pin:
        return base+fallback(x)
    j = pad.bit_count()//2
    if j:
        p,q,u,v = u,v,p,q
    # p rigid singleton, q a permission. The other component
    # and clocks outside this interval are frozen.
    a = int(p!=0)
    b = int(p==3)
    e = int(bool(u & v))
    jf = j0 = int(bool(p & q))
    r = 4*(2*b+a*e)+j0+jf
    tag = fallback(x) if r not in (4,6) else int(r==6)
    outside = pad & (1 if j else 4)
    F = u.bit_count()+v.bit_count()+outside.bit_count()
    return (j*13+F)*K+r*D+tag


def cube():
    T = [record(x) for x in range(1<<12)]
    for x,t in enumerate(T):
        assert t%2 == answer(x)
        cost["words"] += 1
        for j in range(12):
            if not x>>j&1:
                assert t <= T[x | (1<<j)]
                cost["edges"] += 1


def sweeps():
    for left,right in product((1,2),repeat=2):
        for perm in product((0,1),repeat=2):
            chain = []
            for q in range(4):
                j = q//2
                pad = (1 << q)-1
                def trial(permission):
                    a,b,c,d = left,left,right,right
                    if j == 0:
                        b = permission
                    else:
                        d = permission
                    return raw(a,b,c,d,0,pad)
                switch = (left,right)[j]
                good = record(trial(3))
                fixed = record(trial(switch))
                deleted = record(trial(3 ^ switch))
                assert good==fixed and good>deleted
                chain.append(good if perm[j] else fixed)
                cost["paired"] += 1
            assert chain[0] == chain[1] < chain[2] == chain[3]
            cost["flat intervals"] += 2


def bad():
    # A guard sign must be read only through its ordered phase. All
    # digit values, including wrong guesses, must clip away.
    for w in range(2,13):
        for p,r,t,s in product(range(3),range(3),range(w),range(w)):
            assert (w*p+t >= w*r+s) == (p>r or (p>=r and t>=s))
            cost["cuts"] += 1
    # A maximum code on a plateau need not be small globally.
    chain = [record((1<<8) | ((1<<i)-1)) for i in range(9)]
    assert len(set(chain))==9


if __name__ == "__main__":
    cube()
    sweeps()
    bad()
    print(dict(cost))
