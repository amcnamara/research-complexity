"""Measured excess and stochastic domination tests. NumPy, no random inputs required."""
import numpy as np

rng = np.random.default_rng(20261220)
tol = 1e-11


def obstruction():
    v = np.array([1,1,0])/np.sqrt(2)
    r = np.array([2,0,np.sqrt(2)])/np.sqrt(6)
    h = np.array([1,-1,-np.sqrt(2)])/2
    fit = np.stack([v,v,r])/np.sqrt(3)
    P = np.eye(3)-np.outer(h,h)
    assert np.max(abs(fit@P-fit)) < tol and P[1,2] < 0
    tested = 0
    for k in range(5,22):
        t = 2.**(-k)
        vt = np.sqrt(1-t*t)*v+t*np.array([0,0,1])
        x = np.stack([v,vt,r])/np.sqrt(3)
        assert abs(np.sum(abs(x*x-fit*fit))/2-t*t/3) < tol
        assert abs(np.sum((x-x@P)**2)-t*t/6) < tol
        _, _, vt_svd = np.linalg.svd(x)
        directions = [h, vt_svd[-1]]
        for _ in range(100):
            norm = h+t*rng.uniform(-1,1,3)
            directions.append(norm/np.linalg.norm(norm))
        for norm in directions:
            z = norm if norm[2] < 0 else -norm
            assert z[0] >= .25 and z[1] <= -.25 and z[2] <= -.5
            success = (x@(np.eye(3)-np.outer(z,z)))**2
            excess = success - x*x
            assert max(excess[0,1], excess[1,0]) >= t/48-tol
            tested += 1
        a = np.pi/4+t
        u = np.array([np.cos(a), np.sin(a)])
        assert abs(.5-u[0]**2-np.sin(t)*np.cos(t)) < tol
    return tested


def sequential(n, signed):
    # A common law, but independent suffix partitions and fitted tables.
    v = rng.uniform(.95,1.05,2**n)
    v /= np.linalg.norm(v)
    p = v*v
    state, upper = v.copy(), p.copy()
    alpha, L = 0., 0.
    for i in range(1,n):
        m = 2**(n-i)
        cells = list(np.array_split(rng.permutation(m),max(1,m//3)))
        q, M = np.zeros((m,m)), np.zeros((m,m))
        for c in cells:
            u = rng.uniform(.95,1.05,len(c))
            if signed and i == 1 and c is cells[0]:
                # Sign-changing blocks must be unused by the nonnegative fit.
                u[0] *= -1
            u /= np.linalg.norm(u)
            q[np.ix_(c,c)] = np.outer(u,u)
            M[np.ix_(c,c)] = (u*u)[:,None]
        fit = p.reshape(-1,m)@M.T
        if signed and i == 1:
            fit[:,cells[0]] = 0
            fit /= fit.sum()
        assert np.max(abs(np.sqrt(fit)@q-np.sqrt(fit))) < tol
        alpha += abs(fit.flatten()-p).sum()/2
        L += np.sum((v.reshape(-1,m)@q-v.reshape(-1,m))**2)
        state = (state.reshape(-1,m)@q).flatten()
        upper = (upper.reshape(-1,m)@M.T).flatten()
        assert np.all(state**2 <= upper+tol)
    loss = 1-np.dot(state,state)
    assert L <= 2*alpha+tol and loss <= 4*L+tol
    assert np.maximum(upper-p,0).sum() <= 2*alpha+tol
    out = state**2
    out[np.argmax(out-p)] += loss
    assert abs(out-p).sum()/2 <= 10*alpha+tol


if __name__ == "__main__":
    print(obstruction(), "fitted, optimal and perturbed planes")
    for i in range(128):
        sequential(5+i%4, i%8 < 4)
    print("128 sequential laws with disjoint positive or signed blocks")
