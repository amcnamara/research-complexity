"""Finite controls for the fixed-game variance proof. Requires numpy."""
import numpy as np

rng = np.random.default_rng(88523)
norm = np.linalg.norm
X, Y, Z = (np.array([[0.,1.],[1.,0.]]), np.array([[0,-1j],[1j,0]]),
           np.diag([1.,-1.]))
pauli = np.array([X,Y,Z])
I = np.eye(2)
eps = 2e-12


def unit(n):
    v = rng.normal(size=(n,3))
    return v/norm(v,axis=1)[:,None]


def entropy(psi,axes):
    rest = sorted(set(range(psi.ndim))-set(axes))
    size = int(np.prod([psi.shape[i] for i in axes]))
    m = psi.transpose(axes+rest).reshape(size,-1)
    s = np.linalg.svd(m,compute_uv=False)**2
    return -s[s>0]@np.log(s[s>0])


def info(psi,receiver):
    r = [receiver]
    return (entropy(psi,r+[0,1])+entropy(psi,r+[4])
            -entropy(psi,r)-entropy(psi,r+[0,1,4]))


def probe(n,m):
    p, q = rng.dirichlet(2*np.ones(n)), rng.dirichlet(2*np.ones(m))
    D = rng.choice([-1.,1.],size=(n,m))
    a,b = unit(n),unit(m)
    A,B = np.einsum('ik,kab->iab',a,pauli),np.einsum('ik,kab->iab',b,pauli)
    c = a@b.T
    i,j = np.unravel_index(np.argmin(abs(c)),c.shape)
    v = 1-c[i,j]**2
    K = (A[i]@B[j]-c[i,j]*I)/np.sqrt(v)
    assert norm(K.conj().T+K)+norm(K.conj().T@K-I)<eps
    t = rng.uniform(.0001,.08)
    z = np.sqrt(1-t*t)
    psi = np.zeros((n,m,n,m,2),complex)
    phi = np.zeros((n,m,n,m,2,2),complex)
    gain = 0
    for x,y in np.ndindex(n,m):
        w = p[x]*q[y]
        h = np.trace(K.conj().T@A[x]@B[y]).real/2
        s = 1 if D[x,y]*h>=0 else -1
        W = (z*I+s*t*K if x==i else I)/np.sqrt(2)
        assert norm(W@W.conj().T-I/2)<eps
        psi[x,y,x,y] = np.sqrt(w)*np.array([z,t] if x==i else [1,0])
        phi[x,y,x,y] = np.sqrt(w)*W
        gain += w*D[x,y]*(np.vdot(W,A[x]@W@B[y]).real-c[x,y])
    assert gain+eps >= 2*t*z*p[i]*q[j]*np.sqrt(v)-2*t*t
    h = entropy(psi,[4])
    assert abs(info(psi,3)-h)+abs(info(phi,2)-h)<eps


def kernel(p):
    # Split each of the two labels into duplicate settings on both sides.
    weights = np.array([.3*p,.7*p,.4*(1-p),.6*(1-p)])
    M = np.outer(weights,weights)
    M[2:,2:] *= -1
    Q = np.block([[np.diag(M.sum(1)),-M],[-M.T,np.diag(M.sum(0))]])/2
    vals,U = np.linalg.eigh(Q)
    assert min(vals)>-eps
    r = np.sum(vals<eps)
    assert r==(2 if p<.75 else 1)
    if r==1:
        return
    f = U[:,:2]@np.array([1.,0.])
    f = f-np.mean(f)
    f /= norm(f)
    for t in [.15,.03,.006]:
        W = np.stack([np.sqrt(1-t*t*f*f),t*f],axis=1)
        d = np.trace(W.T@Q@W)
        c = W[:4]@W[4:].T
        v = np.sum(abs(M)*(1-c*c))
        assert 0<d<t**4 and v>.01*t*t
        assert abs(np.sum(M*(1-c))-d)<eps
        assert norm(Q@W)**2 <= norm(Q,2)*d+eps
        # Column replacement on Alice followed by two weighted centerings.
        A = np.einsum("ik,kab->iab",W[:4],pauli[:2])
        B = np.einsum("ik,kab->iab",W[4:],pauli[:2])
        F = np.einsum("ij,iab->jab",M,A)/M.sum(0)[:,None,None]
        target = np.sign(M)[:,:,None,None]*(A[:,None]@B-c[:,:,None,None]*I)
        raw = np.sign(M)[:,:,None,None]*(A[:,None]@F-c[:,:,None,None]*I)
        centered = raw-np.einsum("i,ijab->jab",weights,raw)[None,:]
        centered -= np.einsum("j,ijab->iab",weights,centered)[:,None]
        assert norm(target-centered) < 100*np.sqrt(d)
        assert norm(np.einsum("i,ijab->jab",weights,centered))<eps
        assert norm(np.einsum("j,ijab->iab",weights,centered))<eps
        assert abs(np.einsum("ij,ijab->",abs(M),abs(target)**2)/2-v)<eps


if __name__ == '__main__':
    for n,m in [(2,3),(3,4),(5,3)]:
        for _ in range(16):
            probe(n,m)
    kernel(.8)
    kernel(1/np.sqrt(2))
    print('48 Clifford probe tests, duplicate-question kernels of ranks 1 and 2')
