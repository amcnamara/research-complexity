"""Numerical checks of the local flag compression and CHSH vector identity."""
import numpy as np

rng = np.random.default_rng(885)
u = 1/np.sqrt(2)
I, X, Z = np.eye(2), np.array([[0, 1], [1, 0]]), np.diag([1., -1.])
P = [np.diag([1., 0.]), np.diag([0., 1.])]
kron = np.kron
norm = np.linalg.norm
dot = np.vdot
bell = I.flatten()*u
flip = Z.flatten()*u
basis = np.kron(bell.reshape(4, 1), I)
proj = basis @ basis.T
minus = np.kron(flip.reshape(4, 1), I)
sign = kron(kron(Z, I), I)
initial = kron(basis, basis) @ bell
Oa = kron(P[0], Z) + kron(P[1], X)
Ob = kron(P[0], (Z+X)*u) + kron(P[1], (Z-X)*u)
D = np.diag([(-1)**((i//32)*((i//4)%2)) for i in range(64)])


def check(state, a, b):
    # Local index order: reference, restored input, residual qubit.
    A, B = [[op[:2,:2], op[2:,2:]] for op in (a,b)]
    O = D @ kron(kron(I, a), kron(I, b))
    iso = kron(basis, basis)
    psi = iso.T @ state
    zeta = iso @ psi
    w = norm(state-zeta)**2
    d = u*norm(psi)**2-dot(zeta, O@zeta).real
    da = norm(psi)**2-sum(norm(kron(t,I)@psi)**2 for t in A)/2
    db = norm(psi)**2-sum(norm(kron(I,t)@psi)**2 for t in B)/2
    r = sum(norm((kron(I,B[y])-u*kron(A[0]+(-1)**y*A[1],I))@psi)**2
            for y in range(2))/2
    assert abs(da+db+r-2*np.sqrt(2)*d) < 1e-12
    T = minus @ ((A[0]@A[1]-A[1]@A[0])/2) @ basis.T
    W = kron(T,sign)
    assert norm(O@zeta-u*(zeta+W@zeta))**2 <= 49*d+1e-12
    kappa = dot(state, W@state)
    assert dot(state,O@state).real-u <= np.sqrt(2)*abs(kappa)+51*w+1e-12
    # Actual compression of Alice, preserving the complex off-diagonal.
    flag = np.zeros((2,2),dtype=complex)
    for y, part in enumerate(np.split(state.reshape(8,8),2,axis=1)):
        rho = part @ part.conj().T
        p = np.trace((np.eye(8)-proj)@rho).real
        c = (-1)**y * np.trace(T@rho)
        flag += np.array([[np.trace(rho)-p,c],[c.conjugate(),p]])
    assert abs(flag[0,1]-kappa) < 1e-12
    assert np.linalg.eigvalsh(flag)[0] > -1e-12
    assert flag[1,1].real <= w+1e-12


def rotation(n, scale):
    r = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    _, v = np.linalg.eigh(r+r.conj().T)
    return (v*np.exp(1j*scale*rng.normal(size=n)))@v.conj().T


if __name__ == "__main__":
    for s in (0., 1e-6, 0.001, .03, .2, 1.):
        for _ in range(12):
            a, b, g = [rotation(4,s) for _ in range(3)]
            # A controlled residual unitary leaves both references uniform.
            state = initial.reshape(2,2,2,2,2,2).astype(complex)
            state[1,:,:,1,:,:] = np.einsum('ijkl,ajbl->aibk',g.reshape(2,2,2,2),
                                           state[1,:,:,1,:,:])
            a, b = a@Oa@a.conj().T, b@Ob@b.conj().T
            check(state.flatten(),a,b)
            check(state.reshape(8,8).T.flatten(),b,a)
    print("144 directional CHSH and flag checks passed")
