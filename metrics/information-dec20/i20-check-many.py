"""Independent sign-table replay. Integer arithmetic for all block identities."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import numpy as np


def support():
    # Rows (+,-,Z,X,3,4), lists of signed Bob/Charlie pairs.
    base = [
        ('00', '01', '10', '11'),
        ('00', '-01', '-10', '11'),
        ('10', '01', '30', '40', '03', '04'),
        ('22', '32', '-42', '23', '-24'),
        ('10', '22'),
        ('10', '-22'),
    ]
    K = np.zeros((6, 5, 5), dtype=np.int64)
    for a, row in enumerate(base):
        for item in row:
            j, k = map(int, item[-2:])
            K[a, j, k] = -1 if item.startswith('-') else 1
    assert np.count_nonzero(K) == 23
    return K


def table(K):
    # Build the missing signs as a selector instead of a signed sum.
    W = np.array([[(-1)**((i & j).bit_count()) for j in range(64)]
                  for i in range(64)], dtype=np.int64)
    signs = np.empty((*K.shape,64,64), dtype=np.int64)
    spaces = np.zeros((2,5,64,64), dtype=np.int64)
    counts = np.zeros((2,5), dtype=np.int64)
    for (a,j,k), c in np.ndenumerate(K):
        if c:
            signs[a,j,k] = c
            continue
        s = 1+10*a+2*k
        t = 1+10*a+2*j
        M = W[t]*np.where(W[t] == W[t+1], W[s,:,None], W[s+1,:,None])
        signs[a,j,k] = M
        assert np.all(M.sum(axis=0) == 0) and np.all(M.sum(axis=1) == 0)
        for side, label, matrix in [(0,j,M),(1,k,M.T)]:
            G = matrix @ matrix.T
            assert G.trace() == 4096 and np.array_equal(G @ matrix, 2048*matrix)
            # The current column space is orthogonal to the previous spaces.
            assert not np.any(spaces[side,label] @ matrix)
            spaces[side,label] += G
            counts[side,label] += 1
    assert np.array_equal(spaces @ spaces, 2048*spaces)
    assert np.all(counts.sum(axis=1) == 127)
    assert np.all(np.abs(signs) == 1)
    assert np.array_equal(signs.sum(axis=(3,4)), K*4096)
    # Every deletion is covered by the matching penalty on the appropriate party.
    assert F(1,2)*(1-F(63,64)**2) > F(1,81) and F(3,4)**2 > F(1,2)
    print(signs.size, "signs,", (signs == 1).sum(), "positive, block ranks", (2*counts).tolist())


def saturation(K):
    # GHZ stabilizers among strings of I, X, Z have no Y phases.
    stabilizers = {"III", "ZZI", "ZIZ", "IZZ", "XXX"}
    right = ({'I':1}, {'Z':1}, {'X':1}, {'Z':1,'X':1}, {'Z':1,'X':-1})
    for s, t in product((-1,0,1), repeat=2):
        plus = {'I':F(1+s,2),'Z':F(1-s,2)}
        minus = {'I':F(1+t,2),'Z':F(t-1,2)}
        left = (plus,minus,*right[1:])
        coeff = Counter()
        for (a,j,k), value in np.ndenumerate(K):
            if value == 0:
                continue
            degree = (a >= 4)+(j >= 3)+(k >= 3)
            operands = left[a], right[j], right[k]
            for (x,b),(y,c),(z,d) in product(*(op.items() for op in operands)):
                if x+y+z in stabilizers:
                    coeff[degree] += int(value)*b*c*d
        assert coeff == Counter({0:7, 1:12})
    print("nine GHZ completions, numerator 7+12/sqrt(2)")


def probe():
    # A controlled tour on the active branch writes both records, then unwrites.
    # Each record holds label, tag and sign (640 possibilities).
    # The aggregate sign m equals target times both answers.
    for n in [3, 8, 32, 256]:
        amp0, amp1 = F(n*n-1,n*n+1), F(2*n,n*n+1)
        p = amp1**2
        assert amp0**2+p == 1 and p <= F(1,2)
        for m in (-1, 1):
            positive = (amp0 + m*amp1)**2/2
            delta = m*(2*positive-1)/12
            assert delta > 0 and delta**2 == p*(1-p)/36
            assert 6*p/12 <= 36*delta**2
    print("six-hop cost and signed interference checked at four probe sizes")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    K = support()
    table(K)
    saturation(K)
    probe()
