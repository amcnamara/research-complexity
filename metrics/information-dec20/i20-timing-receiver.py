"""Finite tests of receiver charges and Schmidt localization. Requires numpy."""
import numpy as np

rng = np.random.default_rng(88520)
I, Z, X = np.eye(2), np.diag([1., -1.]), np.array([[0., 1.], [1., 0.]])
norm = np.linalg.norm
u = 1/np.sqrt(2)
K = Z @ X
eps = 2e-11


def entropy(lam):
    x = np.array(lam)
    x = x[x > 0]
    return -x @ np.log(x)


def h(p):
    return entropy([p, 1-p])


def marginal_entropy(state, axes):
    rest = sorted(set(range(state.ndim))-set(axes))
    w = state.transpose(list(axes)+rest).reshape(2**len(axes), -1)
    return entropy(np.linalg.svd(w, compute_uv=False)**2)


def cmi(state, receiver, ref, msg):
    S = lambda a: marginal_entropy(state, a)
    return S(receiver+ref)+S(receiver+msg)-S(receiver)-S(receiver+ref+msg)


def probe(t):
    # axis order RX RY A B M [retained half]
    c, s = np.cos(t), np.sin(t)
    first = np.zeros((2,)*5)
    second = np.zeros((2,)*6)
    bias = 0.
    for x,y in np.ndindex(2,2):
        first[x,y,x,y] = np.array([c, (-1)**x*s])/2
        v = u*(c*I+(-1)**(x+y)*s*K)
        second[x,y,x,y] = v/2
        a, b = (Z,X)[x], u*(Z+(-1)**y*X)
        bias += (-1)**(x*y)*np.vdot(v, a@v@b.T)/4
    cost = h(s*s)
    assert abs(cmi(first,[3],[0,1],[4])-cost) < eps
    assert abs(cmi(second,[2],[0,1],[4])-cost) < eps
    assert abs(marginal_entropy(second,[4])-np.log(2)) < eps
    assert abs(bias-u*(c*c-s*s+2*c*s)) < eps
    return (cost-h(((bias-u)*u)**2))/((bias-u)**2*np.log(2))


def one_way(z):
    # axis order RX RY A B private-copy message Alice-half Bob-half
    w = np.zeros((2,)*8)
    bias = 0.
    for x,y,k in np.ndindex(2,2,2):
        q = (1+(-1)**(x+k)*z)/2
        w[x,y,x,y,k,k] = np.sqrt(q)*u*I/2
        p = (1+(-1)**k*z)/2
        b = (p*Z+(-1)**y*(1-p)*X)/np.hypot(p,1-p)
        bias += (-1)**(x*y)*q*np.trace((Z,X)[x]@b)/8
    assert abs(cmi(w,[3,7],[0,1],[5])-(np.log(2)-h((1+z)/2))) < eps
    assert abs(bias-u*np.sqrt(1+z*z)) < eps


def directional(lam, H):
    sigma = np.diag(lam)
    amp = np.sqrt(lam)
    E = amp[:,None]*H.T*amp[None,:]
    assert abs(np.trace(E)) < eps
    J = entropy(lam)-sum(entropy(np.linalg.eigvalsh(sigma+i*E))
                         for i in [-1,1])/2
    # Include coincident eigenvalues by continuity.
    x, y = lam[:,None], lam[None,:]
    xx, yy = np.maximum(x,y), np.minimum(x,y)
    diff = (xx-yy)/yy
    quotient = np.divide(np.log1p(diff),diff,out=np.ones_like(diff),where=diff>0)
    assert J+eps >= .5*np.sum(xx*quotient*abs(H.T)**2)
    return J


def test_matrix(state, a, width):
    # local basis = logical Bell flag (+ or -), residual qubit
    A, amp, BT = np.linalg.svd(state)
    B = BT.T
    lam = amp**2
    HA = A.conj().T @ np.kron(X,I) @ A
    HB = B.conj().T @ np.kron(X,I) @ B
    good = np.diag([1.,0.])
    DA = A.conj().T @ np.kron(good,K) @ A
    DB = B.conj().T @ np.kron(good,-K) @ B
    Jx, Jy = directional(lam,HA), directional(lam,HB)
    L, logs = -2*np.log(a), np.log(lam)
    v = logs[:,None]-logs[None,:]+L
    b = width*L
    assert L > 4*b+2
    t = np.minimum(abs(v)/b,1)
    # Autocorrelation of normalized sine on [0,1].
    g = (1-t)*np.cos(np.pi*t)+np.sin(np.pi*t)/np.pi
    g[t == 1] = 0
    filt = lambda W: g*W
    mass = lambda W: norm(amp[:,None]*W)**2
    T = HB@DB
    V = filt(T)
    p = mass(V)
    assert norm(V,2) <= 1+eps and p <= mass(T)+eps
    N = HB*(abs(np.floor(logs)[:,None]-np.floor(logs)[None,:]+L) <= 4*b+1)
    F = DB*(abs(v-L)>3*b)
    R = HB-N
    assert norm(V-filt(N@DB)-filt(R@F)) < eps
    assert (L-4*b-2)*mass(N) <= Jy+eps
    mismatch = norm(DB*amp-amp[:,None]*DA.T)**2
    tail = norm(F*amp)**2
    assert tail <= 3*np.exp(-3*b)+2*mismatch+eps
    budget = np.sqrt(Jy/(L-4*b-2))+a*np.exp(b/2)*norm(R,2)*np.sqrt(tail)
    assert np.sqrt(p) <= budget+eps
    val, vec = np.linalg.eigh(np.eye(4)-V@V.conj().T)
    root = (vec*np.sqrt(np.maximum(0,val)))@vec.conj().T
    corr = lambda W: np.sum((amp[:,None]*HA*amp)*W)
    r = corr(V@root)
    assert abs(r-corr(V)) <= p+eps
    eig = np.linalg.eigvalsh([[1-p,r],[r.conjugate(),p]])
    assert min(eig) >= -eps and h(p)-entropy(eig) <= Jx+eps
    return p, mass(T), abs(r)


def sample(s, noise):
    W = np.zeros((2,2,2,2),complex)
    for x,y in np.ndindex(2,2):
        v = np.sqrt(1-s*s)*I+(-1)**(x+y)*s*K
        if noise:
            v = v+s*noise*(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
        W[x,:,y,:] = v/(2*norm(v))
    U = np.kron(u*(Z+X), I)
    return U@W.reshape(4,4)@U.T


if __name__ == '__main__':
    for t in [.3,.1,.01,.001,.0001]:
        print('angle, excess over h2(a²) per gain²', t, probe(t))
    for z in np.linspace(0,1,21):
        one_way(z)
    ratios = []
    for s in [.01,.001,.0001]:
        for noise in [0., .03, .2, 1.]:
            for _ in range(12):
                state = sample(s,noise)
                for width in [.04,.1,.16]:
                    p,m,r = test_matrix(state,s,width)
                    if noise == 0:
                        assert abs(p-s*s) < s**4
                        assert abs(r-s*np.sqrt(1-s*s)) < s**3
                    ratios.append(p/m)
    print('one-way checks 21, matrix checks',len(ratios),
          'filtered/raw range', min(ratios),max(ratios))
