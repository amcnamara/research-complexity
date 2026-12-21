"""Generalized repetition transfer. Python 3.13 + NumPy."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
import numpy as np


def decode(x, length):
    b = int(x.bit_count() * 2 > length)
    return b, x ^ (b*((1 << length)-1))


def inner(e, f, b, m):
    """Compute the four signed contributions of a cat and a Hadamard."""
    terms = {}
    for c in (0, 1):
        bits = c*((1 << m)-1)
        r, syndrome = decode(bits ^ e, m)
        phase = (bits & f).bit_count() + b*c
        for out in (0, 1):
            key = (out, syndrome)
            terms[key] = terms.get(key, 0)+(-1)**(phase+r*out)
    [(key, x)] = [(k, v) for k,v in terms.items() if v]
    assert abs(x)==2
    return key[0], key[1], x//2


def small_code():
    # Exhaust all Pauli patterns on a 3 x 3 block. The two amplitudes
    # share a syndrome. Count logical errors including relative phases.
    m = K = 3
    table = []
    for e,f in product(range(1 << m), repeat=2):
        weight = 397**(m-(e|f).bit_count())
        table.append((e.bit_count() <= m//2, f.bit_count()%2, weight,
                      tuple(inner(e,f,b,m) for b in (0,1))))
    mass = bad_mass = fail_mass = good = 0
    for cells in product(table, repeat=K):
        weight = prod(cell[2] for cell in cells)
        mass += weight
        success = all(c[0] for c in cells) and sum(c[1] for c in cells)<=K//2
        results = []
        for b in (0,1):
            decoded = [row[3][b] for row in cells]
            word = sum(item[0] << i for i,item in enumerate(decoded))
            out, outer = decode(word, K)
            results.append((out, outer, tuple(z[1] for z in decoded),
                            prod(z[2] for z in decoded)))
        assert results[0][1:3] == results[1][1:3]
        exact = (results[0][0], results[1][0]) == (0,1) and \
                 results[0][3] == results[1][3]
        if success:
            assert exact
            good += 1
        else:
            bad_mass += weight
        if not exact:
            fail_mass += weight
    assert mass == 400**(m*K)
    assert 0 < fail_mass < bad_mass < mass
    return len(table)**K, good, float(F(fail_mass,mass))


def tail(m,p):
    return sum(comb(m,j)*p**j*(1-p)**(m-j)
               for j in range(m//2+1, m+1))


def estimates():
    cases = 0
    for m in range(1,24,2):
        for k in range(1,26,2):
            bias = F(99,100)**m
            assert tail(m,F(1,200)) <= F(1,4)**m
            assert tail(k,(1-bias)/2) <= 1/(k*bias**2)
            cases += 1
    return cases


def cuts(m,k):
    v = np.zeros((2,1 << m))
    v[:,0] = 1
    v[:,-1] = (1,-1)
    W = np.ones((2,1))
    for _ in range(k):
        W = (W[:,:,None]*v[:,None,:]).reshape(2,-1)
    W /= 2**(k/2)
    assert np.allclose(W@W.T, np.eye(2))
    largest = 0
    for t in range(1,m*k):
        pair = W.reshape(2,1<<t,-1)
        for a in pair:
            assert np.linalg.matrix_rank(a) <= 2
        joint = np.linalg.matrix_rank(pair.reshape(2<<t,-1))
        assert joint <= 4
        largest = max(largest,joint)
    return m*k-1, largest


if __name__ == "__main__":
    print("patterns, certified good, logical failure",small_code())
    print("exact tail pairs",estimates())
    print("internal cuts and maximum joint rank",
          [cuts(m,k) for m,k in ((3,3),(3,5),(5,3))])
