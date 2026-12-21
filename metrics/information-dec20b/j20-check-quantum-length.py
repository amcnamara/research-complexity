"""Exact complex Pauli Choi checks, noisy pushforward and onset controls."""
from fractions import Fraction as F
from math import factorial


def pauli(d, u, j):
    """Unnormalized I,X,Z,Y tensor products act by a phase i^k and XOR."""
    x, z = divmod(u,d)
    return j ^ x, ((x & z).bit_count()+2*(j & z).bit_count()) % 4


def choi(d, loop):
    """Integer real and imaginary parts, in units of 1/(8*d^3)."""
    m=d*d
    terms=[(0,0,4*m)] + [(i,j,1) for i in range(m)
                          for j in range(m) if abs(i-j)==1]
    if loop:
        terms.append((m-1,m-1,1))
    mat=[[[0,0] for j in range(m)] for i in range(m)]
    for i,j,c in terms:
        for col in range(m):
            a,b=divmod(col,d)
            u,x=pauli(d,j,a)
            v,y=pauli(d,i,b)
            phase=(y-x)%4
            mat[u*d+v][col][phase%2]+=c*(1 if phase<2 else -1)
    # Subtract input marginal from identity and tensor with I/d.
    reset=[]
    for i in range(m):
        a,b=divmod(i,d)
        row=[]
        for j in range(m):
            c,e=divmod(j,d)
            w=[8*m*d*int(i==j),0]
            if b==e:
                for h in range(2):
                    w[h]-=sum(mat[a*d+k][c*d+k][h] for k in range(d))
            assert all(x%d==0 for x in w)
            row.append([x//d for x in w])
        reset.append(row)
    for M in (mat,reset):
        for i,row in enumerate(M):
            for j,(x,y) in enumerate(row):
                assert M[j][i]==[x,-y]
            assert sum(abs(x-4*m*int(i==j))+abs(y)
                       for j,(x,y) in enumerate(row))<2*m
    for a in range(d):
        for c in range(d):
            for p in range(2):
                assert sum(M[a*d+k][c*d+k][p] for k in range(d)
                           for M in (mat,reset))==8*m*d*int(a==c and p==0)


def update(v,loop,T,noisy):
    # slowed with t=1/T. Keep scaled Hermitian coordinates, trace is v[0].
    m=len(v)
    fast=[4*m*v[0]]+[0]*(m-1)
    for j in range(1,m):
        fast[j-1]+=v[j]
        fast[j]+=v[j-1]
    fast[-1]+=int(loop)*v[-1]
    z=[a+(T-1)*8*m*x for x,a in zip(v,fast)]
    r=[8*m*v[0]-fast[0]]+[0]*(m-1)
    if noisy:
        return [[199*a+b for a,b in zip(z,r)],[a+199*b for a,b in zip(z,r)]]
    return [z,r]


def check(d,T,noisy):
    m=d*d
    h=2*m-1
    den=8*m*T*(200 if noisy else 1)
    levels=[[[1]+[0]*(m-1)] for _ in range(2)]
    for j in range(1,h+1):
        levels=[[child for v in nodes for child in update(v,b,T,noisy)]
                for b,nodes in enumerate(levels)]
        masses=[[v[0] for v in nodes] for nodes in levels]
        for xs in masses:
            assert min(xs)>0 and sum(xs)==den**j
        diff=[b-a for a,b in zip(*masses)]
        if j<h:
            assert not any(diff)
        else:
            tv=F(sum(map(abs,diff)),2*den**h)
            assert tv==(F(99,100) if noisy else 1)*F(1,8*m*T)**h
            if not noisy:
                assert diff==[1,-1]+[0]*(len(diff)-2)


def budgets(d):
    h=2*d*d-1
    Delta=F(1,(8*d*d)**h * 2**(2*h+1)*factorial(h))
    k=64*(1//Delta)**2
    assert k*Delta**2==64
    H=1024*k
    for n in (2*h*H,(2*h+1)*H-1,3*h*H+1):
        b=n//H
        assert b>=2*h and F(1,2*b)<=F(H,n)
        assert F(16*b*k,n)+F(1,33)<F(3,64)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for d in (1,2,4,8):
        for loop in (False,True):
            choi(d,loop)
    for d in (1,2):
        for T in (1,2,2**70):
            for noisy in (False,True):
                check(d,T,noisy)
    for d in range(1,9):
        budgets(d)
    print("8 exact Choi pairs, 12 first differences, 24 onset checks")
