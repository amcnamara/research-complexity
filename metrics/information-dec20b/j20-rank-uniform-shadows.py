"""Uniform records and the decoded effects. Python 3.13 with NumPy."""
from fractions import Fraction as F
from itertools import product
import numpy as np

I = np.eye(2)
X = I[::-1]
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1,-1])
paulis = (X,Y,Z)


def summarize(record):
    sign = 1
    k = 0
    for axis,s in record:
        if axis == 2:
            return axis,s
        k += axis
        sign *= s
    return k%2, sign*(-1)**(k//2)


def raw(b):
    """All matrices multiplied by 6^b. Gaussian integers of small magnitude."""
    n = 2**b
    out = {z: np.zeros((n,n),complex) for z in product(range(3),(-1,1))}
    for record in product(out,repeat=b):
        matrix = np.ones((1,1))
        for axis,sign in record:
            matrix = np.kron(matrix,I + sign*paulis[axis])
        out[summarize(record)] += matrix
    assert np.array_equal(sum(out.values()),6**b*np.eye(n))
    return out


def through_channel(b):
    """Build (2) in the adjoint picture, including every noncode label."""
    n = 2**b
    counts = [2**j*3**(b-1-j) for j in range(b)]
    assert sum(counts) == 3**b-2**b
    out = {}
    for axis,sign in product(range(3),(-1,1)):
        # Off-code diagonal terms of each signed projector are obtained
        # from the actual bits of the string, never by assuming code support.
        unit = I + sign*paulis[axis]
        scale = 2**(b-1) if axis == 2 else 2**(2*b-2)
        mult = sum(counts) if axis == 2 else 1
        effect = np.zeros((n,n),complex)
        effect[np.ix_([0,n-1],[0,n-1])] = mult*unit
        for row in range(1,n-1):
            bits = [int(x) for x in format(row,f"0{b}b")]
            effect[row,row] = (sum(w*unit[x,x] for w,x in zip(counts,bits))
                               if axis == 2 else 1)
        out[axis,sign] = scale*effect
    return out


def check_measurements():
    for b in range(1,6):
        data = raw(b)
        expected = through_channel(b)
        for key in expected:
            assert np.array_equal(data[key],expected[key])
        if b == 2:
            # First Z returns bit 1 on 01 with probability 2/5 given a Z.
            assert 5*data[2,-1][1,1] == 2*(data[2,-1]+data[2,1])[1,1]
            # The YYYY sign convention already matters at YY. Forgetting
            # the correction cancels the code coherence and exposes 01,10.
            bad = np.kron(X,X)+np.kron(Y,Y)
            assert bad[0,3] == 0 and bad[1,2] == 2
    print("raw records",sum(6**b for b in range(1,6)),"full effects",30)


def likelihood():
    checks = 0
    for n in range(1,97):
        H = 2**((n-1).bit_length())
        p = F(1,2*H)
        b = 1
        while F(2,3)**(b+1) >= p:
            b += 1
        q = F(2,3)**b
        assert p <= q < 3*p/2
        for k in range(n+1):
            good = (q/p)**k * ((1-q)/(1-p))**(n-k)
            assert good >= F(1,4)
            checks += 1
    print("likelihood classes",checks)


if __name__ == "__main__":
    check_measurements()
    likelihood()
