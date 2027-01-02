"""Evaluate the contrast on the two explicit Hamming terms in REFLECT (8)."""
from contrast import table


def check(b, radix):
    # Only the three affected edges vary. The offset covers the
    # translated zero and any omitted fixed digit blocks.
    pos = [1, radix, radix**2]
    a = [q << b for q in pos]
    base = (radix//2)*sum(pos)+4*sum(a)
    cap = radix**6
    beta = sum(a)
    weight = [c*u for c in a for u in (1,2,-1,-2)]
    left = table((1,1,1))
    right = table((-1,1,1))
    F = G = D = H = 0
    hits = 0
    for sx, ix, x in left:
        u = base+sum(si*w for si,w in zip(sx,a))
        for sy, iy, y in right:
            v = base+sum(si*w for si,w in zip(sy,a))
            density8 = 8+9*sum(c*d*(3*(i == j)-1)
                               for c,d,i,j in zip(sx,sy,ix,iy))
            first = 0
            total = 0
            dist = 0
            for i,(p,q,w) in enumerate(zip(x,y,weight)):
                if p == q:
                    continue
                dist += 1
                row = cap//2-(2*p-1)*w*u
                col = cap//2+(2*p-1)*w*v
                assert min(row,col) >= 0
                total += row+col
                if i == 1 and p == 1:
                    first = row
            assert total == cap*dist-(u-v)**2
            F += density8*first
            G += density8*total
            D += (u-v)**2
            H += density8*dist
            hits += 1
    assert 12*F == -weight[1]*beta*8*hits
    assert G == -8*D and H == 0
    return hits


if __name__ == "__main__":
    print("Packed pairs", sum(check(b, 1 << (b+5)) for b in (0, 1, 11, 137)))
