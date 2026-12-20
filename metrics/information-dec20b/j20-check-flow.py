"""A skew first letter, an independent middle, and a rare final atom.

All flow and conditional probabilities are rational. The last stress
test checks the capped trace update numerically at tied modes.
"""
from fractions import Fraction as F
from itertools import product
import numpy as np


def paired(k, rare):
    theta = F(1, 2**k)
    rho = min(theta/2, F(1, 100))
    d = rho/2**rare
    lam = rho/F(100*3*100*2)
    px, pb = (F(4, 5), F(1, 5)), (F(1, 3), F(2, 3))
    phi = (F(1, 2), F(-2))
    letters = (-1, 0, 1)
    assert sum(p*u for p, u in zip(px, phi)) == 0
    assert sum(p*u*u for p, u in zip(px, phi)) == 1

    def last(x, z):
        return d if z == 0 else (1-d)*(1+theta*phi[x]*z)/2

    def law(x, b, z):
        return px[x]*pb[b]*last(x, z)

    # The hidden coordinate of the last-letter probe is r. Two
    # siblings share the initial x, with independent suffix letters.
    r = (1-d)*theta
    assert min(law(x, b, z) for x, b, z in product(range(2), range(2), letters)) >= 0
    for t in (1, 2):
        if t == 1:
            gram = sum(law(x, b, a)*pb[b2]*last(x, c)*a*c
                       for x, b, b2, a, c in product(range(2), range(2), range(2),
                                                    letters, letters))
        else:
            gram = sum(law(x, b, a)*last(x, c)*a*c
                       for x, b, a, c in product(range(2), range(2), letters, letters))
        assert gram == r*r
        assert d < rho <= r
        # h2(z)=(z,0) in the swapped basis. h1(bz)=(0,z)
        # in the original basis only in the second dual round.
        # At cut 1 the constant is orthogonal to the chosen h1.
        constant_phi = sum(p*u for p, u in zip(px, phi))
        h1 = 0 if t == 1 else 1
        assert all(h1*z*constant_phi == 0 for z in letters)
        for z in letters:
            first, second = (d, 0) if z == 0 else ((1-d)/2, z*r/2)
            objective = sum(a*px[x]*phi[x]*last(x, a)
                            for x, a in product(range(2), letters))
            assert objective == r
            # R2 columns in swapped coordinates, R1 constant.
            for u, v in ([(1, 0)] if t == 1 else [(1, 0), (0, r)]):
                at_two = z*v
                adjoint = sum(h1*z*p*v for p in pb)
                assert at_two == adjoint
            assert first+second*phi[0] == last(0, z)

    # Use the augmented bases (1, r phi), ignoring zero and duplicate
    # columns. Force every signed child at z=0 strictly negative.
    pay = residual = F(0)
    signed = {}
    for z in letters:
        u, v = (d, 0) if z == 0 else ((1-d)/2, F(z, 2))
        pay += abs(u)+abs(v)
        for x in range(2):
            assert u+v*r*phi[x] == last(x, z)
        for b in range(2):
            a, c = pb[b]*(-u if z == 0 else u), pb[b]*v
            pay += abs(a)+abs(c)
            residual += abs(a-pb[b]*u)+r*abs(c-pb[b]*v)
            for x in range(2):
                root = px[x]*(a+c*r*phi[x])
                signed[x, b, z] = root
                pay += abs(root)
    assert residual == 2*d
    assert residual+lam*pay/2 <= 2*rho
    assert all(signed[x, b, 0] < 0 for x, b in product(range(2), repeat=2))

    # At the rare atom both reverse levels fall back to symbol 0.
    def sample_mass(x, b, z):
        if z == 0:
            return d if x == b == 0 else 0
        return signed[x, b, z]

    tv = sum(abs(law(*w)-sample_mass(*w)) for w in signed)/2
    assert sum(sample_mass(*w) for w in signed) == 1
    assert tv == d*(1-px[0]*pb[0]) <= 12*rho


def rotations():
    rng = np.random.default_rng(937)
    for j in range(128):
        # Threshold ties at both 1 and 2, and an exact zero.
        d = np.array([0., 1., 1., 1.5, 2., 2., 3.])
        f = rng.normal(size=len(d))
        f /= np.linalg.norm(f)
        x = np.diag(d)+np.outer(f, f)
        s, u = np.linalg.eigh(x)
        h = u[:, s >= 2] @ u[:, s >= 2].T
        gain = np.minimum(s, 2).sum()-np.minimum(d, 2).sum()
        parts = h.diagonal()[d <= 1].sum()+np.linalg.norm(f-h@f)**2
        assert gain+1e-10 >= parts >= np.sum(f[d <= 1]**2)/2-1e-10


if __name__ == "__main__":
    for i in range(1, 61):
        for j in (3, 512, 4096):
            paired(i, j)
    rotations()
    print("180 exact two-dual and signed fallback cases, 128 spectral checks")
