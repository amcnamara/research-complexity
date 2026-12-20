"""Path tests for biased inputs, conditional entropy and label thinning."""
import numpy as np

p0 = 1/np.sqrt(2)
I, X, Z = np.eye(2), np.array([[0.,1.],[1.,0.]]), np.diag([1.,-1.])
K = Z@X


def entropy(x):
    y = np.asarray(x)
    y = y[y>0]
    return -y@np.log(y)


def cost(state, receiver):
    def S(*axes):
        other = sorted(set(range(state.ndim))-set(axes))
        a = state.transpose(list(axes)+other).reshape(2**len(axes), -1)
        return entropy(np.linalg.svd(a,compute_uv=False)**2)
    # RX RY Alice-switch Bob-switch Alice-label Bob-label wire [retained half]
    return (S(*receiver,0,1)+S(*receiver,6)-S(*receiver)-S(*receiver,0,1,6))/2


def path(p,delta):
    q, h = 1-p, abs(p-p0)
    s = h+np.sqrt(delta)
    a, r = 2*p*q, 2*p-1
    g0 = max(0,(q*q-p*p*r*r)/(a*(p*p+q*q)))
    f = lambda g: p*np.sqrt(1-a*g)+q*np.sqrt(r*r+a*g)
    u = f(g0)
    if p>p0:
        D, g = s*s, s
        scale = delta*s*np.log(1/s)
    else:
        D, g = delta, g0+np.sqrt(delta)
        scale = delta**2/s*np.log(1/delta)
    prob = [p,q]
    ell = np.array([np.sqrt(q/p),-np.sqrt(p/q)])
    t = 4*D/np.sqrt(s)
    angles = t*ell/(2*np.sqrt(p*q))
    activation = delta/D
    first = np.zeros((2,)*7)
    second = np.zeros((2,)*8)
    m = 2*g-g*g
    A = [Z,(1-g)*Z+np.sqrt(m)*X]
    B = [p*Z+(-1)**y*q*A[1] for y in [0,1]]
    c0, c1 = np.sqrt(1-a*g0),np.sqrt(r*r+a*g0)
    score = err = 0.
    for y, c in enumerate([c0,c1]):
        w = B[y]
        B[y] = w/np.linalg.norm(w,2)
        err += prob[y]*c*np.linalg.norm(B[y]-w/c)**2/4
    slope = a*(q/c1-p/c0)/2
    assert abs(u-f(g)+slope*(g-g0)-err)<1e-13
    for x,y in np.ndindex(2,2):
        w = prob[x]*prob[y]
        base = np.sqrt(w*(1-activation))
        first[x,y,0,0,x,y,0] = second[x,y,0,0,x,y,0,0] = base
        b = angles[x]
        z = np.sqrt(w*activation)
        first[x,y,1,1,x,y] = z*np.array([np.cos(b),np.sin(b)])
        W = (np.cos(b)*I+(-1)**y*np.sin(b)*K)*p0
        second[x,y,1,1,x,y] = z*W
        W = (np.cos(r*b)*I-np.sin(r*b)*K)@W
        score += w*(-1)**(x*y)*np.vdot(W,A[x]@W@B[y].T)
    det = p*q*np.sin(angles[0]-angles[1])**2
    e = 2*det/(1+np.sqrt(1-4*det))
    exact = activation*entropy([e,1-e])
    for paid in [cost(first,[3,5]),cost(second,[2,4])]:
        assert abs(2*paid-exact)<2e-13
    assert score-u > D
    return (score-u)/D,exact/scale


def thinning():
    rng = np.random.default_rng(88522)
    for _ in range(300):
        p = p0+rng.uniform(-.03,.03)
        q = 1-p
        m = 10.**rng.uniform(-4,-1)
        w = m*10.**rng.uniform(-5,-1)
        a = m*rng.uniform(.5,1.5,2)
        b = w*rng.uniform(.5,1.5,2)
        z = np.sqrt(a*b)*rng.uniform(0,1,2)*np.exp(2j*np.pi*rng.random(2))
        Q = [np.array([[a[i],z[i],0],[np.conj(z[i]),b[i],0],[0,0,1-a[i]-b[i]]])
             for i in range(2)]
        S = lambda x: entropy(np.linalg.eigvalsh(x))
        J = lambda t: S(t*Q[0]+(1-t)*Q[1])-t*S(Q[0])-(1-t)*S(Q[1])
        A,B,c = np.mean(a),np.mean(b),(z[0]-z[1])/2
        twist = S(np.diag([A,B]))-S([[A,c],[c.conjugate(),B]])
        assert J(p)+1e-13 >= 2*q*J(.5)
        assert J(.5)+1e-13 >= twist
        assert twist+1e-13 >= abs(c)**2/(A+B)*np.log(A/B)


if __name__ == '__main__':
    for sign in [-1,1]:
        tests = []
        for d in [1e-5,1e-7,1e-9]:
            for h in [0,d,np.sqrt(d),2*np.sqrt(d),d**.4,.2/np.log(1/d),.02]:
                tests.append(path(p0+sign*h,d))
        print(sign,len(tests),'min/max gain and cost ratios',
              np.min(tests,axis=0),np.max(tests,axis=0))
    thinning()
    print("300 thinning and sign tests passed")
