"""Small linear-algebra tests for many-rows.md."""
from itertools import product, combinations
from functools import reduce
from operator import xor


def image(A,v):
    return reduce(xor,(x for i,x in enumerate(A) if v>>i&1),0)


def bounds():
    count=0
    for m in range(1,6):
        for k in range(1,6):
            for sizes in product(range(k+1),repeat=m):
                for c in range(1,k+1):
                    assert c*sum(sizes)<=k*sum(min(c,s) for s in sizes)
                    count+=1
    print("capped patterns",count)


def eliminate():
    # Three occupied rows with two, two, one independent coordinates.
    # Arbitrary rank-at-most-three corrections in the basis of the pivot readings.
    good=0
    for A in product(range(8),repeat=5):
        ids=[]
        span={0}
        for i,x in enumerate(A):
            if x not in span:
                ids.append(i)
                span=span|{v^x for v in span}
        assert len(ids)<=3
        all_ones=31
        adjust=next(sum(1<<i for i in S) for t in range(len(ids)+1)
                    for S in combinations(ids,t) if reduce(xor,(A[i] for i in S),0)==image(A,all_ones))
        left=all_ones^adjust
        assert image(A,left)==0 and left.bit_count()>=5-len(ids)
        assert 2*sum(bool(left&row) for row in (3,12,16))>=5-len(ids)
        good+=1
    print("correction maps",good)


def cuts():
    # Columns (1,3) in the two checks give the even subspace at m=8.
    # The same choices of marked outputs work for all seven basis requests.
    m=8
    tests=0
    for mask in range(2**m):
        bit=int(mask.bit_count()>m//2)
        marked=[i for i in range(m) if mask>>i&1 != bit]
        assert len(marked)<=m//2
        for j in range(1,m):
            original=residual=target=0
            for i in (0,j):
                p=(mask>>i)&1
                z=3<<(2*i)
                alt=1<<(2*i+1-p)
                original ^= z ^ alt
                residual ^= (0 if i in marked else z)^alt
                target ^= 1<<(2*i+bit)
            assert residual==target
            assert original^residual == reduce(xor,(3<<(2*i) for i in marked if i in (0,j)),0)
            tests+=1
    print("one shared cut for each mask, tested records",tests)


if __name__ == "__main__":
    bounds()
    eliminate()
    cuts()
