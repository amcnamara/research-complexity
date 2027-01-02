"""Check the switch, its low digits, and the whole extended table.
The coefficient test uses arbitrary small integer signed quadratics
at a common zero. All readings are multiplied by 2C."""
from itertools import combinations, product
from fractions import Fraction
from math import comb


def switch(S):
    C = comb(S,2)
    K = 2**30
    M = 2**12
    offset = K*(S-2)//S
    assert offset*S == K*(S-2) and K//C > M
    high = 17<<44
    B = [high,high,high+1]
    T = [high+K,high,high+1]
    D = [high+K,high,high]
    X = [high+K,high,high+2]
    U = [high,high+K,high+1]
    tags = [B,T,D,X,U]
    for i,j in ((0,1),(0,4),(1,2),(2,3)):
        assert dist(tags[i],tags[j])==1
    labels = [()]+[(i,) for i in range(3)]+list(combinations(range(3),2))
    def slope(term,t):
        return -S*sum(t[l] for l in term)+2*C*int(len(term)==2 and all(t[l] for l in term))
    readings = {tuple(slope(term,t) for t in product((0,1),repeat=3)) for term in labels}
    assert len(readings)==len(labels)
    for i,j in combinations(range(3),2):
        assert all(slope((i,j),t)-slope((i,),t)-slope((j,),t)==2*C*t[i]*t[j]
                   for t in product((0,1),repeat=3))
    count = 0
    for a,b,c in product(range(-3,4),repeat=3):
        p = max(0,-a)+max(0,-c)
        q = max(0,-b)
        assert max(p,q) < M and p+q < K//C
        for i,j,u in product((0,1),repeat=3):
            phi = a*i+b*j+c*i*j
            positive = max(0,a)*i+max(0,b)*j+max(0,c)*i*j+max(0,-c)*i*(1-j)
            assert positive-p*i-q*j==phi and positive>=0
            common = 2*C*(phi+M*(1-u)*(i+j))
            vals = [common+offset*S*(1-u)+(x-high)*(2-S*(1-u))
                    +2*(y-high+z-high-1) for x,y,z in tags]
            A,t,d,x,s = vals
            assert (A==2*C*phi if u else A>0)
            paid = positive+(M-p)*(1-u)*i+(M-q)*(1-u)*j
            paid += u*(p*(1-i)+q*(1-j))
            assert t==2*C*paid+(2*K-2*C*(p+q))*u
            assert t==common+2*K*u and (t==0)==(not any((u,i,j)))
            assert (d==-2 if t==0 else d>0)
            assert x>0 and s>0 and d==t-2 and x==t+2
            for term,h in product(labels,(1,2)):
                v = d+h*(2+slope(term,(i,j,u)))
                assert v>=0 and (v==0)==(h==1 and i+j+u==0)
                count += 1
    print("Size and switch checks",S,count)
    padded = [tag+[0]*6 for tag in tags]
    for k in range(6):
        for h in (1,2):
            tag = padded[2].copy()
            tag[k+3] = h
            assert dist(tag,padded[2])==1 and dist(tag,padded[0])==3
            padded.append(tag)
    return padded


def dist(a,b):
    return sum((x^y).bit_count() for x,y in zip(a,b))


def table(tags):
    n = 4
    words = list(product((0,1),repeat=n))
    # The sublist is paid independently of the two common distance
    # lists. Here parity just supplies disjoint source index sets.
    rows = [(z,i) for z in words for i in range(len(tags)) if i!=2 and (i or not sum(z)%2)]
    cols = [(z,i) for z in words for i in (0,2) if i or sum(z)%2]
    c = 12
    tests = 0
    def literal(z):
        return [((1<<c)-1)*i for i in z]
    for (x,i),(y,j) in product(rows,cols):
        d = dist(tags[i],tags[j])
        measured = dist(literal(x)+tags[i],literal(y)+tags[j])
        assert measured == c*dist(x,y)+d
        for alpha in (Fraction(1),Fraction(2,3),Fraction(1,2**256)):
            base = c*(dist(x,y)-alpha/c) if i==j==0 else 0
            first = c*dist(x,y) if i else 0
            second = c*dist(x,y) if not i and j else 0
            pad = d-alpha if i or j else 0
            assert min(base,first,second,pad) >= 0
            assert base+first+second+pad == measured-alpha
            tests += 1
    print("Exact shared-table entries",tests)


if __name__ == "__main__":
    for S in (16,32,64,128):
        markers = switch(S)
    table(markers)
