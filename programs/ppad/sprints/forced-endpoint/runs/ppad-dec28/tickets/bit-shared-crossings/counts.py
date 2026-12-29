"""Check conditional interval addressing and exact prefix drops on synthetic traces."""
from collections import Counter
from itertools import product
from math import log2


def address_checks():
    # Test all short catalogues of binary strings with multiplicity.
    cases = 0
    end = list(product((0,1), repeat=3))
    for counts in product(range(3),repeat=8):
        total = sum(counts)
        if not total:
            continue
        for b in range(1,5):
            scale = 1 << b
            left = 0
            for word,w in zip(end,counts):
                if w*scale>total:
                    code = (scale*left+total-1)//total
                    rank = code*total//scale
                    assert 0<=code<scale and left<=rank<left+w
                    prefix = ()
                    for _ in range(3):
                        zero = prefix+(0,)
                        c = sum(z for j,z in zip(end,counts) if j[:len(zero)]==zero)
                        bit = int(rank>=c)
                        if bit:
                            rank-=c
                        prefix += (bit,)
                    assert prefix==word and rank<w
                    cases += 1
                left += w
    return cases


def rows(m):
    return 1+2*m+8*m*(m-1)


def multiplicity(domain, desired):
    # Group coordinates by their input histories, without listing any maps.
    # For one observed projection pattern the recorded truth bit is fixed.
    types = Counter(zip(*domain))
    a = int(len(set(desired))==1)
    for t,count in types.items():
        p = set(t)
        if len(set(zip(t,desired)))==len(p):
            a += count << (2-len(p))
        for s,other in types.items():
            p = set(zip(t,s))
            if len(set(zip(t,s,desired)))==len(p):
                a += count*(other-int(t==s)) << (4-len(p))
    return a


def count(history):
    c = 1
    for desired,k in Counter(zip(*history[1:])).items():
        c *= multiplicity(history[:-1],desired)**k
    return c


def example(m, pulse, colour):
    # Three live coordinates plus colour. Starting from zero, one goes
    # high immediately, the second copies it, the third is a delayed flag.
    # A switched flag is sticky. The last two configurations coincide.
    q = (3*m)//(2*(m.bit_length()-1))
    k = 4
    hist = [(0,)*m]
    while True:
        x = hist[-1]
        y = (colour,1,x[1],x[2]*pulse)+(x[3],)*q+(0,)*(m-k-q)
        hist.append(y)
        if x==y:
            break
    assert hist[1]!=(0,)*m
    points = []
    prev = (2*rows(m))**m
    for j in range(1,len(hist)):
        c = count(hist[:j+1])
        if j==1:
            assert c==rows(m)**m
            first = c
        if c << m <= prev:
            points.append(j)
            prev=c
    assert points==([1,4] if pulse else [1]), (m,points)
    return points,round((log2(first)-log2(c))/m,5)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("eligible extensions",address_checks())
    for m in (256,512,1024,4096):
        print(m, [example(m,f,b) for f,b in product((0,1),repeat=2)])
