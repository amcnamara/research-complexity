"""Exact finite clipping controls and tests of the selected-law budget."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from math import log2


def clipping():
    count = 0
    for b in (Q(0),Q(1,1024),Q(1,3),Q(1,2),Q(1)):
        for n in (1,2,4,8):
            for i in range(n+1):
                for a,c in product((Q(0),Q(1,9),Q(3,8),Q(1)),repeat=2):
                    mean = (i*a+(n-i)*c)/n
                    lower = (i*min(n*b,a)+(n-i)*min(n*b,c))/n
                    assert min(b,mean)==min(b,lower)
                    count += 1
    return count


def sampler():
    count = 0
    for b,k,m in product((Q(0),Q(1,256),Q(1,5),Q(3,4)),(1,2,4),(1,2,4)):
        for p,a,c in product((Q(1,9),Q(1,2),Q(7,8)),(Q(0),Q(1,9),Q(1)),(Q(0),Q(2,3),Q(1))):
            values = [min(k*b,a),min(k*b,c)]
            prob = [p,1-p]
            mean = sum(w*x for w,x in zip(prob,values))
            goal = min(mean,b)
            scaled = [x*goal/mean if mean else Q(0) for x in values]
            sq,loss = Q(0),Q(0)
            for seq in product(range(2),repeat=m):
                w = Q(1)
                for i in seq:
                    w *= prob[i]
                sq += w*(sum(scaled[i] for i in seq)/m-goal)**2
                loss += w*(goal-min(b,sum(scaled[i] for i in seq)/m))
            assert 0<=loss and loss**2<=sq<=k*b*b/m
            count += 1
    return count


def H(rows, key):
    d = defaultdict(Q)
    for seq,p in rows:
        d[tuple(seq[i] for i in key)] += p
    return -sum(float(p)*log2(p) for p in d.values() if p)


def check_tilt():
    # X -> noisy Y. Bob sends a random flag, Alice answers a masked
    # input bit and Bob privately flips or reuses Y on his own paths.
    count = 0
    for e,u,v in product((Q(0),Q(1,8),Q(1,2)),repeat=3):
        base = []
        for x,y,a,b,c,z in product(range(2),repeat=6):
            p = Q(1,2)*(e if y!=x else 1-e)
            p *= u if a!=y else 1-u
            p *= v if b!=x^a else 1-v
            p *= u if c!=b^y else 1-u
            p *= v if z!=(y if not c else b^a) else 1-v
            if p:
                base.append(((x,y,a,b,c,z),p))
        for flag in range(4):
            rows = [(seq,p) for seq,p in base if flag==0 or seq[0]^seq[5] or
                    (flag==2 and seq[3]) or (flag==3 and seq[1]==seq[4])]
            mass = sum(p for _,p in rows)
            if not mass:
                continue
            rows = [(seq,p/mass) for seq,p in rows]
            def I(left,right,given):
                return H(rows,left+given)+H(rows,right+given)-H(rows,given)-H(rows,left+right+given)
            t = (2,3,4)
            f,r = I((0,),t,(1,)),I((1,),t,(0,))
            c = I((5,),t,(0,1))
            off = gain = 0
            for i,sender in zip(t,(1,0,1)):
                peer = 1-sender
                prev = tuple(range(2,i))
                off += I((peer,),(i,),prev+(sender,))
                gain += I((peer,),(i,),prev)
            ext = I((0,1),t,())
            assert abs(f+r-ext-off+gain)<1e-10
            assert off<=-log2(mass)+1e-10
            assert f+r+c<=H(rows,t)-log2(mass)+1e-10
            count += 1
    return count


if __name__ == "__main__":
    print("Clip identities, sample budgets, selected laws:",clipping(),sampler(),check_tilt())
    # Input-independent private coin. Clipping each private realization
    # before mixing gives the wrong answer already at zero bits.
    correct = sum(min(Q(1,2),Q(1,2)) for z in (0,1))
    early = sum(min(Q(1,2),Q(int(z==a)))/2 for z,a in product(range(2),repeat=2))
    assert (correct,early)==(1,Q(1,2))
    print("After versus before private averaging:",correct,early)
