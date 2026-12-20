"""Finite checks for the original-prefix affinity transfer. NumPy uses floats."""
from itertools import product
from math import sqrt
import numpy as np

rng = np.random.default_rng(20261220)


def grid(p, q, pp, qq, m):
    # Evaluate the learned decision rules against exact masses in the test.
    t = (np.arange(1,m+1)/m)**2
    def one(x, y, xx, yy):
        return np.mean(np.where(t[:,None]*xx <= yy, x, y/t[:,None]).sum(axis=1))
    return (one(p,q,pp,qq)+one(q,p,qq,pp))/2


def check(p, q, pp, qq, m=64):
    a = np.sqrt(p*q).sum()
    b = grid(p,q,p,q,m)
    hat = grid(p,q,pp,qq,m)
    assert -1e-10 <= a-b <= 1/m+1e-10
    assert -1e-10 <= hat-b <= (1+m*m)*max(abs(pp-p).sum(),abs(qq-q).sum())+1e-10
    return abs(hat-a)


def markov(n=7, m=7, repeats=16384):
    # Probe the next letter. Only initial sampled anchors can be repeated.
    def draw(prefix, count):
        bit = np.full(count,prefix[-1]) if prefix else None
        out = []
        for _ in range(n-len(prefix)):
            p = .5 if bit is None else .2+.6*bit
            bit = (rng.random(count)<p).astype(int)
            out.append(bit)
        return np.stack(out,axis=1)
    pools = [[tuple(x[:i]) for x in draw((),m)] for i in range(n)]
    assert all({x[-1] for x in pool} == {0,1} for pool in pools[1:])
    def repeat(i, prefix):
        assert prefix in pools[i]
        return draw(prefix, repeats)
    B, H = [], []
    for i,pool in enumerate(pools):
        data = np.stack([repeat(i,u) for u in pool])
        B.append(np.eye(2)[data[:,:,0]].mean(axis=1))
        nxt = np.eye(2)[data[:,:,1]] if i+1 < n else np.ones((m,repeats,1))
        H.append([((data[:,:,0]==a)[:,:,None]*nxt).mean(axis=1) for a in (0,1)])
    B.append(np.ones((1,1)))
    T = []
    for i,b in enumerate(B[1:]):
        R = b.T@np.linalg.inv(b@b.T+1e-6*np.eye(len(b)))
        T.append([h@R for h in H[i]])
    def eval_law(i,j):
        exact, pred = [], []
        u = pools[i][j]
        for word in product((0,1),repeat=n-i):
            coef = np.eye(m)[j]
            mass = 1.
            prev = u[-1] if u else None
            for t,a in enumerate(word,i):
                mass *= .5 if prev is None else (.8 if a==prev else .2)
                coef = coef@T[t][a]
                prev = a
            exact.append(mass)
            pred.append(coef[0])
        return np.array(exact), np.array(pred)
    laws = [[eval_law(i,j) for j in range(m)] for i in range(n)]
    err = max(abs(x-y).sum() for group in laws for x,y in group)
    vals = []
    for i in range(n-1):
        for p,pp in laws[i]:
            for q,qq in laws[i]:
                vals.append(check(p,q,pp,qq))
            for q,qq in laws[i+1]:
                for letter in np.eye(2):
                    vals.append(check(p,np.kron(letter,q),pp,np.kron(letter,qq)))
    assert err < .08 and max(vals)<.025
    print(len(vals), "within/cross comparisons, max L1 and grid errors", err, max(vals))


if __name__ == "__main__":
    for i in range(201):
        x = np.array([1.,0.])
        y = np.array([i/200,1-i/200])
        assert check(x,y,x,y) <= 1/64+1e-10
    markov()
    # A positive parity bias. Every one-letter feature has zero correlation.
    words = np.array(list(product((0,1),repeat=10)))
    parity = (-1.)**words.sum(axis=1)
    P,Q = (1+.8*parity)/len(words), (1-.8*parity)/len(words)
    assert np.max(abs((P-Q)@words)) < 1e-10
    assert abs(np.sqrt(P*Q).sum()-.6) < 1e-10
    print("201 endpoint grids and rank-two parity control passed")
