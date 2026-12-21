"""Finite checks for the moving origin construction. Python 3.13 and NumPy."""
from itertools import product
from fractions import Fraction as F
import numpy as np


def rotate(x, k):
    k %= len(x)
    return x[k:] + x[:k]


def encode(x, h, g):
    p = (g-h) % len(x)
    return rotate(x,-p), p


def transition_checks():
    total = wrong = phase = 0
    for q in range(1,8):
        words = list(product((0,1),repeat=q))
        for x,g,i,j in product(words, range(q), range(q), range(q)):
            z,p = encode(x,j,g)
            out,r = encode(rotate(x,j-i),i,g)
            assert z == out and r == (p+j-i)%q and z[p] == x[0]
            wrong += (p+i-j)%q != r
            total += 1
        # In a complete sweep test correlated input bits at independently
        # chosen positions on the two physical registers.
        for x,y in product(words,repeat=2):
            for a,b in ((0,0),(1,q-1),(q//2,1)):
                z = rotate(x,-a)
                w = rotate(y,-b)
                s = 1
                for t in range(q):
                    s *= (-1)**(z[(a+t)%q]*w[(b+t)%q])
                assert s == (-1)**sum(u*v for u,v in zip(x,y))
                phase += 1
    print("shifts",total,"wrong sign detected",wrong,"full phases",phase)


def register_checks():
    checks = 0
    peaks = [0]*4
    for q in range(1,5):
        n = 2*q
        def word(p,x):
            return sum((2*(p==k)+x[k])*4**(q-1-k) for k in range(q))
        ops = np.zeros((4,2**n,2**n))
        for p,x in product(range(q),product((0,1),repeat=q)):
            col,row = word(p,x),word((p+1)%q,x)
            ops[0,col,col] = 1
            ops[1,row,col] = 1
            ops[2,col,col] = x[p]
            ops[3,row,col] = x[p]
        assert np.array_equal(ops[1]@ops[2],ops[3])
        for i, bound in enumerate((2,4,3,12)):
            for cut in range(1,n):
                a,b = 2**cut,2**(n-cut)
                mat = ops[i].reshape(a,b,a,b).transpose(0,2,1,3).reshape(a*a,b*b)
                r = np.linalg.matrix_rank(mat,tol=1e-10)
                assert r <= bound
                peaks[i] = max(peaks[i],int(r))
                checks += 1
    print("register cuts",checks,"peaks",peaks)


def product_checks(rng):
    # A changed pair of pointer bits, a changed selector and two static
    # data bits. Include arbitrary coherences with illegal 00 and 11.
    I = np.eye(2)
    X = I[::-1]
    Y = np.array([[0,-1j],[1j,0]])
    total = 0
    for _ in range(20):
        v = rng.normal(size=32)+1j*rng.normal(size=32)
        v /= np.linalg.norm(v)
        legal = np.zeros_like(v)
        legal[8:24] = v[8:24]
        mass = np.vdot(legal,legal).real
        assert 0 < mass < 1
        legal /= np.sqrt(mass)
        for source in ((0,1,0),(1,0,1)):
            target = tuple(1-bit for bit in source)
            sign = rng.choice([-1,1],size=4)
            row = sum(c*2**(2-i) for i,c in enumerate(target))
            col = 7-row
            T = np.kron(np.outer(np.eye(8)[row],np.eye(8)[col]), np.diag(sign))
            want = np.vdot(v,T@v)
            after = np.vdot(legal,T@legal)
            assert abs(after-want) <= 1-mass+1e-12
            got = 0j
            for bases in product((0,1),repeat=3):
                coef = 1
                vec = np.eye(1)
                weights = np.ones(1)
                for b,t in zip(source,bases):
                    # |0><1|=(X+iY)/2 for input b=1.
                    coef *= (1 if t==0 else 1j*(2*b-1))/2
                    eig,U = np.linalg.eigh(X if t==0 else Y)
                    vec = np.kron(vec,U)
                    weights = np.kron(weights,eig)
                probs = abs(np.kron(vec,np.eye(4)).conj().T @ v)**2
                got += coef*(np.kron(weights,sign) @ probs)
            assert abs(got-want) < 1e-12
            total += 1
    print("coherent illegal and legal scores",total)


def rank_checks(rng):
    # Two legal clock positions, two pointer positions, two data bits
    # per side. Decode after preparing a complex rank-two physical vector.
    count = 0
    seen = set()
    for _ in range(24):
        def mat(a,b):
            return rng.standard_normal((a,b))+1j*rng.standard_normal((a,b))
        v = mat(4*16,2) @ mat(2,16)
        w = np.zeros((2*8,8),complex)
        for clock,x,y,g,h in product(range(2),range(4),range(4),range(2),range(2)):
            def label(i,t):
                z,p = encode((i//2,i%2),clock,t)
                return 4*(2**p)+2*z[0]+z[1]
            w[8*clock+2*x+g,2*y+h] = v[16*(2**clock)+label(x,g), label(y,h)]
        r = np.linalg.matrix_rank(w,tol=1e-10)
        assert r <= 4
        seen.add(int(r))
        count += 1
    print("decoded ranks",seen,"trials",count)


def budgets():
    for m in range(1,65):
        L = 9*m+1
        n = 2*L+1+40*m
        H = 2**((n-1).bit_length())
        t = F(1,L**30)
        pz = 1-F(1,2*H)
        assert pz**n >= F(1,2)
        assert F(1,4*H)**15 * pz**(n-15) >= F(1,2*(4*H)**15)
        assert 8*m**4*(8*m)**2*(4*H)**15*t <= F(512*64**15,L**9)
        assert L**61*t*t == L
    print("exact budgets",64)


if __name__ == "__main__":
    rng = np.random.default_rng(9113)
    transition_checks()
    register_checks()
    product_checks(rng)
    rank_checks(rng)
    budgets()
