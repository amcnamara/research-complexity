"""Small checks for the two-arm construction. Python 3.13 and NumPy."""
from fractions import Fraction as F
from itertools import product
import numpy as np


def check_path():
    # Exact LDL pivots with the positive endpoint first.
    tests = 0
    for m in (1, 2, 5, 7, 11, 23, 32, 64, 128, 256, 512):
        length = 9*m + 1
        a = F(1, 4*length)
        p = F(2)
        for _ in range(2*length-2):
            p = 2 - 1/p
            assert p > 0
        assert 1 - a - 1/p == a
        # Summing each arm against itself cancels all but one edge.
        assert 2*(length-1) + (1-a) - 2*(length-1) == 1-a
        tests += 1
    return tests


def rotations(n):
    # Each step rotates the two registers and phases the first bits.
    mask = (1 << n)-1
    def step(x):
        return ((x << 1) & mask) + (x >> (n-1))
    count = 0
    for i, j, s in product(range(1 << n), range(1 << n), range(2)):
        x, y, v = i, j, 0
        for _ in range(n):
            x, y = step(x), step(y)
            v ^= (x & y & s)
        assert (x, y, v) == (i, j, s*((i & j).bit_count() % 2))
        count += 1
    return count


def tiny_block():
    # One bit for EACH scratch and one data bit on each side, two gates
    # per arm. This tests the algebra, not the asymptotic rank threshold.
    S, LA, RA, A, LB, RB, B = np.indices((2,)*7).reshape(7, -1)
    D = len(S)
    X = np.eye(D)[np.arange(D) ^ (D//2)]
    Z = X * (1-2*A*B)[None, :]
    W = 4*3-1-1/12
    I = np.eye(D)
    J = np.zeros((6, D, 6, D))
    signs = [1-2*LA*LB, 1-2*RA*RB]
    ctrl = 1-2*S*A*B
    gates = np.stack([signs[0]*ctrl, signs[0], np.ones(D), np.ones(D),
                      signs[1], signs[1]*ctrl])
    for i in range(5):
        J[i, :, i, :] += I
        J[i+1, :, i+1, :] += I
        J[i, :, i+1, :] -= I
        J[i+1, :, i, :] -= I
    for i, sign in ((0, 1), (5, -1)):
        J[i, :, i, :] += (I-sign*X)/2 - (I+sign*X)/24
    for i, g in enumerate([ctrl, *signs[:1], np.ones(D), signs[1], ctrl]):
        J[i, :, i+1, :] *= g
        J[i+1, :, i, :] *= g
    assert np.isclose(np.trace(J.reshape(6*D, -1)), W*D)
    K = gates[:, :, None, None]*J*gates[None, None, :, :]
    assert np.allclose(K[:3, :, 3:, :].sum((0, 2)), -I)
    for arm, sign in [(slice(3), 1), (slice(3, 6), -1)]:
        V = K[arm, :, arm, :].sum((0, 2))
        assert np.allclose(V, I+(I-sign*Z)/2 - (I+sign*Z)/24)
        assert np.isclose(np.trace(V@(I+sign*Z))/D, 1-1/12)
    # Hermitian product coefficient matrix at the party cut.
    M = J.reshape(6, 16, 8, 6, 16, 8).transpose(0, 1, 3, 4, 2, 5)
    return np.linalg.matrix_rank(M.reshape(-1, 64))


def random_complex(rng, shape):
    return rng.normal(size=shape) + 1j*rng.normal(size=shape)


def opposing_projections(rng, d):
    # Two scratch labels x,y and one data label on each side.
    # Left fibers use Alice z=(data,other scratch); on Bob reverse roles.
    # Collapse unused registers into private multiplicities. Include
    # independent opposite gates via the data-controlled selector phase.
    # axes: selector, A data, A left, A right, A env,
    # B data, B left, B right, B env
    dims = (2, 2, 2, 2, 9, 2, 2, 2, 9)
    s, a, l, r, _, b, u, v, _ = np.ogrid[tuple(slice(n) for n in dims)]
    phase = 1-2*s*a*b
    logical = 1-2*a*b
    fl = [[], []]
    loc = [[], []]
    for i, gate in enumerate([1-2*l*u, 1-2*r*v]):
        for g in (1, gate, gate*phase):
            A = random_complex(rng, (np.prod(dims[:5]), d))
            B = random_complex(rng, (np.prod(dims[5:]), d))
            fl[i].append((A @ B.T).reshape(dims)*g)
            loc[i].append((A.reshape(*dims[:5], d), B.reshape(*dims[5:], d)))
    # Project A left/env onto span used in right slices at each (a,r).
    pa = {}
    for i, j in product(range(2), repeat=2):
        rows = [A[k,i,:,j,:,:].reshape(18,d)
                for A, _ in loc[1] for k in range(2)]
        U = np.linalg.qr(np.hstack(rows))[0]
        pa[i,j] = U@U.conj().T
    pb = {}
    for i, j in product(range(2), repeat=2):
        rows = [B[i,j,:,:,:].reshape(18,d) for _, B in loc[0]]
        U = np.linalg.qr(np.hstack(rows))[0]
        pb[i,j] = U@U.conj().T
    def apply(x, is_a):
        order = (1,3,2,4,0,5,6,7,8) if is_a else (5,6,7,8,0,1,2,3,4)
        z = x.transpose(order)
        y = z.reshape(2,2,18,-1).copy()
        for key, P in (pa if is_a else pb).items():
            y[key] = P@y[key]
        return y.reshape(z.shape).transpose(np.argsort(order))
    L, R = map(sum, fl)
    pl, pr = apply(L, True), apply(R, False)
    assert np.allclose(apply(R, True), R)
    assert np.allclose(apply(L, False), L)
    assert np.allclose(apply(logical*L[::-1], True), logical*pl[::-1])
    assert np.allclose(apply(logical*R[::-1], False), logical*pr[::-1])
    assert np.allclose(np.vdot(pl, pr), np.vdot(L, R))
    assert np.linalg.norm(pl) < np.linalg.norm(L)
    assert np.linalg.norm(pr) < np.linalg.norm(R)
    return 1


def flat_phase(rng):
    count = 0
    for h, d, b in product(range(1, 8), (1, 3, 5), (1, 2)):
        H = 1 << h
        sign = np.array([[(-1)**((i&j).bit_count()) for j in range(H)]
                         for i in range(H)])
        assert np.array_equal(sign@sign.T, H*np.eye(H))
        # Uniform amplitudes of rank one maximize spread after the phase.
        assert np.allclose(np.linalg.norm((sign/H)[:b])**2, b/H)
        for noisy in (False, True):
            A = random_complex(rng, (2*H, d))
            B = random_complex(rng, (3*H, d))
            if noisy:
                A[:2] *= H
                B[:3] *= H
            M = A@B.T
            M /= np.linalg.norm(M)
            boxes = M.reshape(H, 2, H, 3)
            p = (abs(boxes)**2).sum((1,2,3))
            q = (abs(boxes)**2).sum((0,1,3))
            e = np.maximum(p-2/H,0).sum()+np.maximum(q-2/H,0).sum()
            clip = np.minimum(1,np.sqrt(2/H/p))[:,None,None,None]
            clip = clip*np.minimum(1,np.sqrt(2/H/q))[None,None,:,None]
            assert np.linalg.norm(boxes*(1-clip))**2 <= e+1e-12
            U = np.linalg.qr(random_complex(rng, (2*H, b)))[0]
            test = (boxes*sign[:,None,:,None]).reshape(2*H, 3*H)
            val = np.linalg.norm(U.conj().T@test)
            assert val <= e**0.5+d**0.5*H**(-1/8)+b**0.5*d*2*H**(-3/8)
            count += 1
    return count


if __name__ == "__main__":
    rng = np.random.default_rng(20261221)
    print("clock path pivots", check_path())
    print("cyclic products", sum(rotations(n) for n in range(1, 9)))
    print("small party cut rank", tiny_block())
    print("opposing projections", sum(opposing_projections(rng, d)
                                      for d in (1, 2) for _ in range(5)))
    print("phase and clipping", flat_phase(rng))
