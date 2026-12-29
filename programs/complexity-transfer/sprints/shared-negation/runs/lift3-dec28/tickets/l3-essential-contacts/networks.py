"""Finite checks for overlapping scalar calls and the down-set decision."""
from collections import Counter
from functools import cache
from itertools import product

tot = Counter()
bits = range(2)


def below(z):
    return (j for j in range(4) if j&z==j)


@cache
def clip(truth,z,j,a):
    if z.bit_count()<j:
        return 0
    if z.bit_count()>=j+a:
        return 1
    neg=sum(clip(truth,z&~(1<<i),j,a-1)<<i for i in bits)
    return int(any(truth>>y&1 and (y|neg)==3 for y in below(z)))


def call(truth,z,wgt,l,w):
    return int(any(wgt-z.bit_count()+j>=l and clip(truth,z,j,w) for j in range(3)))


def robust():
    # Sets {0,1} and {1,2} overlap on the middle bit.
    for a in range(16):
        for g in product(range(3),repeat=4):
            # At input j the second call is false, copies
            # its predecessor, or is true.
            B=[sum(int(v+prev>=2)<<j for j,v in enumerate(g)) for prev in bits]
            for x in range(8):
                z=x&3
                y=x>>1
                f=B[a>>z&1]>>y&1
                best=max(B[a>>r&1]>>s&1 for r in below(z) for s in below(y))
                assert f<=best
                l0=x.bit_count()
                for l,w in product(range(4),range(1,4)):
                    first=call(a,z,l0,l,w)
                    answer=call(B[first],y,l0,l,w)
                    if l0>=l:
                        assert answer>=f
                    if l0<l+w:
                        assert answer<=best
                    if not f and answer and l<=l0<l+w:
                        tot['inconsistent guesses'] += 1
                    tot['network uses'] += 1
    # Both calls see the very same single present bit, with
    # a spare absent bit. Correct joint value is z AND not z.
    assert call(10,1,1,0,2)==call(5,1,1,0,2)==1
    assert all((10>>u&1) * (5>>u&1)==0 for u in range(4))


def paths():
    # Two first demands on a three-block path. Arbitrary local masks.
    def present(m,x):
        return bool(m>>x&1)
    for r,s,a,b,hits in product(range(16),range(16),range(4),range(4),range(4)):
        def brute(h,i,j):
            return (present(hits,h) and present(r,2*(1-h)+i)
                    and present(a,i) and present(s,2*i+j) and present(b,j))
        wanted=any(brute(*x) for x in product(bits,repeat=3))
        dp=False
        for h in bits:
            live={1-h} if present(hits,h) else set()
            for edge,m in ((r,a),(s,b)):
                live={j for i in live for j in bits
                      if present(m,j) and present(edge,2*i+j)}
            dp |= bool(live)
        assert dp==wanted
        tot['tables'] += 1


def price():
    for w in range(1,5):
        for size in range(1,13):
            for weight in range(size+1):
                for marked in range(weight+1):
                    i=marked//(2*w)
                    k=weight//w
                    R=1+size//w
                    if not k:
                        continue
                    for t,d,f,b in product(range(4),bits,bits,bits):
                        code=max(2*i+b,d*(2*(k+t)+f))
                        assert i<k
                        assert code==(2*(k+t)+f if d else 2*i+b)
                        assert code<=2*(R+4-1)-1
                        assert max(i+b,d*(k+f))==(k+f if d else i+b)
                        tot['switches'] += 1
                        if 2*k+b>2*(k+t)+f:
                            tot['unsafe tie'] += 1


if __name__=='__main__':
    robust()
    paths()
    price()
    print(dict(tot))
