"""Biased CHSH at the transition. All entropies in nats."""
import numpy as np

p = 1/np.sqrt(2)
q, r = 1-p, 2*p-1
u, alpha = p+q*r, r/16
prob = np.array([p, q])
ell = np.array([np.sqrt(q/p), -np.sqrt(p/q)])
I, Z, X = np.eye(2), np.diag([1., -1.]), np.array([[0.,1.],[1.,0.]])
K = Z@X
rng = np.random.default_rng(88521)
eps = 1e-11
norm = np.linalg.norm


def entropy(state, axes):
    other = sorted(set(range(state.ndim))-set(axes))
    a = state.transpose(axes+other).reshape(2**len(axes),-1)
    v = np.linalg.svd(a,compute_uv=False)**2
    v = v[v>0]
    return -v@np.log(v)


def charge(state, receiver):
    ref, msg = [0,1], [4]
    S = lambda a: entropy(state,a)
    return (S(receiver+ref)+S(receiver+msg)-S(receiver)-S(receiver+msg+ref))/2


def probe(delta):
    m = np.sqrt(delta/(3*alpha))
    t = (delta+alpha*m*m)/(2*p*np.sqrt(m))
    b = t*ell/(2*np.sqrt(p*q))
    A = [Z, np.sqrt(1-m)*Z+np.sqrt(m)*X]
    B = [p*Z+(-1)**y*q*A[1] for y in range(2)]
    B = [v/norm(v,2) for v in B]
    # axes RX RY A-label B-label message [retained half]
    first = np.zeros((2,)*5)
    second = np.zeros((2,)*6)
    score = 0
    for x,y in np.ndindex(2,2):
        w = prob[x]*prob[y]
        c, s = np.cos(b[x]),np.sin(b[x])
        first[x,y,x,y] = np.sqrt(w)*np.array([c,s])
        v = (c*I+(-1)**y*s*K)/np.sqrt(2)
        second[x,y,x,y] = np.sqrt(w)*v
        v = (np.cos(r*b[x])*I-np.sin(r*b[x])*K)@v
        a = t*ell[x]*ell[y]
        assert norm(v-(np.cos(a)*I+np.sin(a)*K)/np.sqrt(2)) < eps
        score += (-1)**(x*y)*w*np.vdot(v,A[x]@v@B[y].T)
    h = entropy(first,[4])
    assert abs(2*charge(first,[3])-h) < eps
    assert abs(2*charge(second,[2])-h) < eps
    assert abs(entropy(second,[4])-np.log(2)) < eps
    return (score-u)/delta, h/(delta**1.5*np.log(1/delta))


def reflection(n):
    Q, _ = np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return (Q*rng.choice([-1.,1.],size=n))@Q.conj().T


def verify(A,B,v):
    a0,a1 = A
    S = (a0@a1+a1@a0)/2
    skew = (a0@a1-a1@a0)/2
    F = [p*a0+q*a1,(p*a0-q*a1)/r]
    d = u
    for x,y in np.ndindex(2,2):
        d -= prob[x]*prob[y]*(-1)**(x*y)*np.vdot(v,A[x]@v@B[y].T).real
    assert abs(d-sum(prob[y]*r**y*norm(F[y]@v-v@B[y].T)**2
                     for y in range(2))/2) < eps
    gap = v-S@v
    z = 2*p*q*np.vdot(v,gap).real
    loss = p*((1-np.sqrt(1-z))**2+(np.sqrt(r*r+z)-r)**2)/2
    assert d+eps >= loss
    assert norm(skew@skew@v) <= 2*norm(gap)+eps
    for x,y in np.ndindex(2,2):
        pred = (-1)**(x*y)*v+p*ell[x]*ell[y]*skew@v
        err = norm((-1)**(x*y)*A[x]@v@B[y].T-pred)
        assert err <= norm(F[y]@v-v@B[y].T)+norm(gap)*p/r+eps
    L, s, R = np.linalg.svd(skew)
    for cutoff in [.01,.3,.8]:
        tail = (L*(s*(s>cutoff)))@R
        assert cutoff*norm(tail@v) <= 2*norm(gap)+eps


if __name__ == "__main__":
    print("target gain ratio and cost coefficient",1,np.sqrt(r/3)/(4*p*q))
    for delta in [1e-4,1e-6,1e-8,1e-10]:
        rates = probe(delta)
        print(delta,*rates)
    assert abs(rates[0]-1) < .001
    for n in [2,5,11,24]:
        for _ in range(25):
            a,b = [[reflection(n) for _ in range(2)] for _ in range(2)]
            v = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            verify(a,b,v/norm(v))
    print("100 reflection families, 300 singular value cuts")
