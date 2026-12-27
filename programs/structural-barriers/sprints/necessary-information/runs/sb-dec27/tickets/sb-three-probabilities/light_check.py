"""Independent controls for the low-weight prefix and unbounded tail reduction."""
from collections import Counter
from itertools import combinations, combinations_with_replacement,product
from fractions import Fraction as F
from light import light, arrays
from counts import span


def generate(degrees):
    # Partition the columns by their least set bit, ignoring leading zeros.
    if not degrees:
        yield ()
        return
    for chosen in combinations_with_replacement(range(1<<(len(degrees)-1)),degrees[0]):
        left=tuple(x-sum((y>>i)&1 for y in chosen) for i,x in enumerate(degrees[1:]))
        if min(left,default=0)<0:
            continue
        for other in generate(left):
            yield tuple(sorted([2*x+1 for x in chosen]+[2*x for x in other]))


def eligible(xs,k,r):
    pairs=[]
    for v in range(1,1<<k):
        d=sum((x&v).bit_count()%2 for x in xs)
        if d<2:return False
        if d==2:pairs.append(v)
    return span(pairs)==r


def compare(k):
    total=0
    for r in range(k,-1,-1):
        a=set(light(k,r))
        b={xs for xs in generate((2,)*r+(3,)*(k-r)) if eligible(xs,k,r)}
        assert a==b,(k,r,len(a-b),len(b-a))
        total+=len(b)
    print("alternative prefix enumeration",k,total,flush=True)


def direct(k,xs):
    # Full ordered tail tuples, all y values, no annihilator counting.
    for b,j,den,row in arrays(k,xs):
        for y in range(1<<k):
            actual=sum(span(a+w)==k for a in combinations(xs+(y,),j)
                       for w in product(range(1<<k),repeat=b))
            score=den-sum(x*(-1)**((v&y).bit_count()%2) for v,x in enumerate(row))
            assert score==actual<<(k*(k-b))
    print("direct check",k,xs,flush=True)


if __name__=="__main__":
    direct(2,(1,2,3))
    direct(3,(1,2,4,5,6))
    compare(5)
