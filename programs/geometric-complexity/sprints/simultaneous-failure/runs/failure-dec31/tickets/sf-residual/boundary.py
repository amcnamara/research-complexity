"""Local arithmetic checks for boundary.md. No lift or method for finding one."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def losses():
    checked = 0
    for m in range(1, 7):
        for y in product((0, 1), repeat=m):
            for mask, x in product((0, 1), repeat=2):
                mismatch = (x-mask)**2
                G = [(x-mask)*(b-mask) for b in y]
                H = [mismatch + (2*mask-1)*(x-mask)*b for b in y]
                K = [mismatch - (2*mask-1)*(x-mask)*b for b in y]
                if not mismatch:
                    assert G == H == K == [0]*m
                else:
                    assert G == [int(b != mask) for b in y]
                    assert H == [1-b for b in y]
                    assert K == [1+b for b in y]
                for k in range(m):
                    if mismatch and all(b == mask for b in y[:k]) and y[k] != mask:
                        assert G[:k+1] == [0]*k + [1]
                    if mismatch and all(y[:k]) and not y[k]:
                        assert H[:k+1] == [0]*k + [1]
                checked += 1
    return checked


def cover():
    # A repeated rival pays on both indices. Diagonal weights must be added.
    checked = 0
    for u in product(range(4), repeat=3):
        for a in product(range(1, 4), repeat=3):
            w = sum(Q(x, y) for x, y in zip(u, a))
            assert all(w*y >= x for x,y in zip(u,a))
            for t in product(range(3), repeat=3):
                D = w*sum(y*z for y,z in zip(a,t))
                d = sum(x*z for x,z in zip(u,t)) - 1
                if d >= 0:
                    assert D >= 1+d
                    checked += 1
    return checked


def split():
    # Retain a label if held out with its designated neighbour in training.
    for n in range(2, 10):
        w = sum(sum(not v[j] and v[(j+1) % n] for j in range(n))
                for v in product((0, 1), repeat=n))
        assert 4*w == n*2**n
    for m in range(1, 65):
        for w in range(m+1):
            assert 1-Q(m-1, m)**w >= Q(w, 2*m)
    # Representatives are preselected. For a binary matrix with a fixed
    # pattern subtracted, rank at most one means all two-row minors vanish.
    checked = 0
    for n in range(1, 5):
        pairs = list(product((0,1), repeat=2*n))
        for ref in pairs:
            count = 0
            for s in pairs:
                z = [a-b for a,b in zip(s, ref)]
                count += all(z[i]*z[n+j] == z[j]*z[n+i]
                             for i in range(n) for j in range(i+1,n))
                checked += 1
            assert count <= comb(n, 1)*2**(2+n-1)
    return checked


if __name__ == "__main__":
    print("price histories", losses())
    print("repeated payments", cover())
    print("shifted matrices", split())
