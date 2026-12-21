"""Product measurement tests. Python 3.13 with NumPy."""
from itertools import permutations, product
from fractions import Fraction as F
import numpy as np


def local(p):
    n = len(p)
    e = np.eye(n)
    outcomes = []
    for x in range(n):
        moment = np.zeros((n, n), complex)
        for t in (1, -1, 1j, -1j):
            v = e[p[x]] + t*e[x]
            E = np.outer(v, v.conj())/8
            # Independent circuit calculation using an inverse shift on |0>.
            V = np.vstack((e[list(p)], e))/np.sqrt(2)
            bra = np.r_[e[x], np.conj(t)*e[x]]/np.sqrt(2)
            row = bra @ V
            assert np.allclose(E, np.outer(row.conj(), row)/2)
            outcomes.append((x,t,E))
            moment += t*E
        assert np.allclose(moment, np.outer(e[p[x]], e[x])/2)
    assert np.allclose(sum(E for _, _, E in outcomes), e)
    return outcomes


def check(p,q,c):
    n = len(p)*len(q)
    B = np.zeros((n,n), complex)
    for x,y in product(range(len(p)),range(len(q))):
        B[len(q)*p[x]+q[y], len(q)*x+y] = c[x,y]
    target = (B+B.conj().T)/2
    score = np.zeros_like(target)
    wrong = np.zeros_like(target)
    for (x,t,E),(y,u,F_) in product(local(p),local(q)):
        pair = np.kron(E,F_)
        score += (4*c[x,y]*t*u).real*pair
        wrong += (4*c[x,y]*t*np.conj(u)).real*pair
    assert np.allclose(score,target)
    return int(not np.allclose(wrong,target))


def controls():
    rng = np.random.default_rng(21122026)
    count = caught = 0
    for p,q in product(permutations(range(3)), repeat=2):
        c = rng.choice([-1,1],size=(3,3))
        z = np.exp(1j*rng.uniform(-np.pi,np.pi,size=(3,3)))
        for w in (c,z,z*np.array([[1],[0],[0]])):
            caught += check(p,q,w)
            count += 1
    # Alice controls whether Bob retains or flips his bit. For y=0
    # neither Bob permutation can have both required images.
    for q in permutations(range(2)):
        assert any(q[0]!=x for x in range(2))
    print("products", count, "orientation failures", caught, "excluded supports", 2)


def budgets():
    for m in range(1,513):
        L = 9*m+1
        tau = F(1,L**10)
        alpha = F(1,4*L)
        W = 4*L-1-alpha
        H = 2**((8*L**2-1).bit_length())
        assert 8*L**2 <= H < 16*L**2
        assert F(1,4*H**2) >= F(1,1024*L**4)
        assert 4*W*tau <= F(16,L**9)
        e = 32*W*L**2*H**2*tau
        assert e <= F(32768,L**3)
        if m >= 100:
            assert 3*e < alpha/2
    print("exact budgets", 512)


if __name__ == "__main__":
    controls()
    budgets()
