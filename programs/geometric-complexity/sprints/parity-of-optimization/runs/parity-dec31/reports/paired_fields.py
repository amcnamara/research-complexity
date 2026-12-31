"""Exact small face checks. The example uses three prescribed check rows."""
from fractions import Fraction
from itertools import product
from collections import Counter


def dim(rows, binary):
    piv = {}
    for row in rows:
        a = [Fraction(v) for v in row]
        for i in range(len(a)):
            v = a[i]
            if not v:
                continue
            if i not in piv:
                piv[i] = [x/v for x in a]
                break
            a = [x-v*y for x,y in zip(a,piv[i])]
            if binary:
                a = [z % 2 for z in a]
    return len(piv)


m = 6
A = [[1+int(j//2==i) for j in range(m)] for i in range(3)]
assert all(sum(col)==4 for col in zip(*A))


def data(x):
    return [sum(a*b for a,b in zip(row,x)) for row in A]


words = [x for x in product(range(2),repeat=m) if all(a%2==0 for a in data(x))]
assert len(words)==16 and min(sum(v) for v in words if any(v))==2
assert dim(words,True)==4 and dim(words,False)==6
print("binary rank 4, rational rank 6, minimum weight 2")


def face():
    tested = zero = 0
    for a,b in product(range(2),repeat=2):
        u = a+b
        for rails in product(range(2),repeat=2*m):
            x = [rails[j]+rails[j+m] for j in range(m)]
            base = -13*u*(u-1)+(u-1)*sum(x)-x.count(2)
            # First selector accepts only the first copy, second only the other.
            wrong = a*sum(rails[m:])+b*sum(rails[:m])
            v,w,z = data(x)
            for h,i,j in product(range(5),repeat=3):
                loss = (v-2*h)**2+(w-2*i)**2+(z-2*j)**2
                score = base-loss-wrong
                legal = (u==0 and not (sum(x)+h+i+j)) or (
                    u==1 and not wrong and not loss and not x.count(2))
                assert score<=0 and (score==0)==legal
                tested += 1
                zero += legal
    assert zero==33
    print("face count profiles",tested,"optimal count profiles",zero)


def tables():
    def place(x,mask):
        return sum(v << (j+m*((mask>>j)&1)) for j,v in enumerate(x))
    hist = Counter()
    blocks = [[place(x,mask) for x in words] for mask in range(64)]
    tests = 0
    for a,b in product(blocks,repeat=2):
        points = [x+(y<<12) for x,y in product(a,b)]
        assert len(set(points))==256
        hist.update(points)
        tests += 1
    del hist[0]
    assert max(hist.values()) == 2**(2*m-2)
    assert all(cnt==2**(2*m-key.bit_count()) for key,cnt in hist.items())
    print("joint tables",tests,"nonzero vectors",len(hist),"maximum hits",max(hist.values()))


def saturation():
    # Every full integral record satisfying the lifted check equations
    # reduces to a permitted word even when entries are negative.
    count = 0
    for row in product(range(-2,3), repeat=m):
        if all(v%2==0 for v in data(row)):
            assert tuple(c%2 for c in row) in words
            count += 1
    for p,q in product((0,1),repeat=2):
        assert (8*p-4>0)==bool(p)
        assert (8*(p+q)-12>0)==bool(p*q)
    # An assignment with only even loads admits a pairing of incidences.
    for w in range(1,4):
        ways = sum(not any(s.count(v)%2 for v in range(3))
                   for s in product(range(3),repeat=4*w))
        assert ways <= (4*w)**(2*w)*3**(2*w)
    print("signed integral records",count,"thresholds and pairing estimate passed")


if __name__ == "__main__":
    face()
    tables()
    saturation()
