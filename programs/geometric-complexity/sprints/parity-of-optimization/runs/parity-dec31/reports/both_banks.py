"""Binary weight, erasure and actual data-flow checks, no optimization test."""
from itertools import combinations, product
from collections import Counter


def dimension(vec):
    basis = {}
    for v in vec:
        while v:
            b = v.bit_length()
            if b not in basis:
                basis[b] = v
                break
            v ^= basis[b]
    return len(basis)


def tensor(u,v,m):
    return sum(v << (i*m) for i in range(m) if (u>>i)&1)


def checks():
    m = 6
    # A has columns 211, 211, 121, 121, 112, 112.
    def legal(x):
        return all(sum((1+(i//2==a))*((x>>i)&1) for i in range(m))%2==0
                   for a in range(3))
    V = [x for x in range(64) if legal(x)]
    basis = [3,12,48,21]
    assert dimension(basis) == dimension(V) == 4 and set(basis)<=set(V)
    B = [tensor(u,v,m) for u,v in product(basis,repeat=2)]
    span = [0]
    for b in B:
        span += [a^b for a in span]
    hist = Counter(x.bit_count() for x in span)
    assert len(set(span))==2**16 and min(k for k in hist if k)>3
    assert hist[4]==9
    tests = 0
    for d in range(4):
        for E in combinations(range(36),d):
            erase = sum(1<<i for i in E)
            assert dimension(x & ~erase for x in B)==16
            tests += 1
    assert dimension(x & ~B[0] for x in B)==15
    # Vary both masks. Every nonzero matrix fixes at least two bits on each side.
    loads = Counter()
    for x in span[1:]:
        rows = sum(bool((x>>(6*i))&63) for i in range(6))
        cols = sum(bool(x & (sum(1<<(6*i+j) for i in range(6)))) for j in range(6))
        assert rows>=2 and cols>=2 and x.bit_count()>=2*rows
        loads[rows+cols]+=1
    assert min(loads)==4
    print("nonzero matrices",len(span)-1,"erasure sets",tests,"sharp loss at 4")


def windows():
    # Seven-bit binary simplex fixture, all seven nonzero words have weight four.
    F=[sum(1<<(j-1) for j in range(1,8) if j & (1<<i)) for i in range(3)]
    cols = [tensor(x,y,7) for x,y in product(F,repeat=2)]
    assert dimension(cols)==9
    assert min(v.bit_count() for v in cols)==16
    ops, terms = [], []
    def add(a,b):
        k = len(ops)
        ops.append((a,b))
        return k
    def total(args):
        t,*rest=args
        for y in rest:
            t=add(t,y)
        return t
    # The additions for the first projection are used by several terminals.
    P=[[total([-1-i*7-j for j in range(7) if (y>>j)&1])
        for y in F] for i in range(7)]
    for x in F:
        for k in range(3):
            v=total([P[i][k] for i in range(7) if (x>>i)&1])
            terms.append(add(v,-50))    # Requested difference against zero.
    def raw(j):
        return 0 if j==-50 else 1<<(-j-1)
    true=[]
    for args in ops:
        a,b=[raw(j) if j<0 else true[j] for j in args]
        true.append(a^b)
    assert [true[i] for i in terms]==cols
    def audit(G):
        direct = 0
        mask = {}
        for i in sorted(G):
            val=0
            for j in ops[i]:
                if j<0:
                    direct |= raw(j)
                else:
                    val ^= mask[j] if j in G else 1<<j
            mask[i]=val
        selected = [j for j in terms if j in G]
        assert direct.bit_count()<16
        assert dimension(mask[i] for i in selected)==len(selected)
        assert dimension(true[i]&~direct for i in selected)==len(selected)
        return len(selected)
    for h in range(1,8):
        assert sum(audit(set(range(i,min(i+h,len(ops))))) for i in range(len(ops)))==9*h
    groups=0
    for j in terms:
        for a,b in combinations([k for k in range(len(ops)) if k!=j],2):
            audit({a,b,j})
            groups+=1
    print("overlapping windows",7*len(ops),"nonconsecutive and other triples",groups)


def local():
    for c,d,p,q in product(range(1,17),range(1,17),range(2),range(2)):
        u=8*(-c-p)+4*(2*c+1)
        v=8*(-d-q)+4*(2*d+1)
        assert (u+v-4>0)==(p==q==0)
        assert min(abs(u),abs(v),abs(u+v-4))>=4
    print("activation tests",16**2*4)


if __name__ == "__main__":
    checks()
    windows()
    local()
