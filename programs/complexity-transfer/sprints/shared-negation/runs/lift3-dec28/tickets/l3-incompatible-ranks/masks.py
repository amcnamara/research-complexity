"""Test zero-boundary saturation on both closures and the parity masks."""
from itertools import product
from collections import Counter
out = Counter()


def cycle():
    # Vertex i has four ports (incoming + twice outgoing). The piece
    # is vertices 0,1, and the charge is at 0. Crossing edges are
    # 1 and 3 in cyclic order.
    P = 16
    pos,neg = bytearray(1<<P),bytearray(1<<P)
    for row in product((0,1), repeat=4):
        pos[sum(1 << (4*i + row[(i-1)%4]+2*row[i]) for i in range(4))]=1
    for tab in product(range(4),repeat=4):
        bits=0
        for i in range(4):
            for x,y in product((0,1),repeat=2):
                if (((tab[(i-1)%4] >> x) ^ (tab[i] >> y)) & 1) == (i==0):
                    bits |= 1 << (4*i+x+2*y)
        neg[bits]=1
    for j in range(P):
        for x in range(1<<P):
            if not ((x>>j)&1):
                pos[x | (1<<j)] |= pos[x]
                neg[x] |= neg[x | (1<<j)]
    face = 0x35
    for x in range(1<<P):
        assert not (pos[x] and neg[x])
        if x & 255 & ~face:
            continue
        active = (x & 0x11)==0x11 or (x & 0x24)==0x24
        y = x|face
        if not active:
            assert not pos[x]
            out["local failures"] += 1
        else:
            assert not pos[x] or pos[y]
            assert not neg[x] or neg[y]
            out["saturated positives"] += pos[x]
            out["saturated negatives"] += neg[x]
    assert out["saturated negatives"]>0


def clock():
    n = 4
    def sign(x):
        return int(all(x & (1 << (2*i)) for i in range(n)))
    def source(x):
        return 2*x.bit_count()+sign(x)
    def build(x):
        j = (x >> (2*n)).bit_count()
        past = all((x >> (2*i)) & 3 == 3 for i in range(j-1))
        a = int(past)
        b = 0
        p = 4*b+2*a+((x >> (2*j))&1)
        masks = [x|sum(3 << (2*i) for i in range(e,j+1,2)) for e in (0,1)]
        r = source(x)
        if p==3:
            assert masks[j%2] == x | (3 << (2*j))
            r = source(masks[j%2])
        if p==2:
            r = 0
        return (8*j+p,r,tuple(masks))
    P = 3*n-1
    codes = [build(x) for x in range(1<<P)]
    heights = [0]*(1<<P)
    for x,(control,r,sub) in enumerate(codes):
        assert r%2 == sign(x)
        out["clock words"] += 1
        for j in range(P):
            if x >> j & 1:
                continue
            y = x | 1<<j
            k,v,m = codes[y]
            assert (control,r) <= (k,v)
            assert all(a|b==b for a,b in zip(sub,m))
            charges = (k-control)+(source(x)!=source(y))
            charges += sum(source(a)!=source(b) for a,b in zip(sub,m))
            assert ((control,r)!=(k,v)) <= charges
            heights[y] = max(heights[y],heights[x]+int((control,r)!=(k,v)))
            out["ordered edges"] += 1
        if control%8 == 3:
            j=control//8
            other = x ^ (2 << (2*j))
            deleted = x ^ (1 << (2*j))
            assert codes[other][:2] == (control,r)
            assert codes[deleted][:2] < (control,r)
            out["coupled"] += 1
    out["toy changes"] = heights[-1]


if __name__ == "__main__":
    cycle()
    clock()
    print(dict(out))
