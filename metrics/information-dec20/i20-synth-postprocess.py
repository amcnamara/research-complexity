"""Posterior list recovery and erasure-mask interpolation checks."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path
import numpy as np


def weight(s, t):
    # 2 integral from 1/2 to 1 of r^s (1-r)^t dr.
    return 2*sum((-1)**i*comb(t,i)*(1-F(1,2)**(s+i+1))/(s+i+1) for i in range(t+1))


def masks():
    for n in (1,2,3,4,8,12,16,20):
        assert sum(comb(n,k)*weight(k,n-k) for k in range(n+1)) == 1
        for k in range(n+1):
            gain = k*weight(k-1,n-k) if k else 0
            loss = (n-k)*weight(k,n-k-1) if k<n else 0
            assert (gain-loss)/2 == int(k==n)-F(1,2**n)
    print("8 exact integrated mask identities")


def scores():
    src = run_path(str(Path(__file__).with_name("i20-coins-seed-region.py")))
    pair, states, reports = [src[k] for k in ("response","states","reports")]
    floor = F(1,2048)
    for u,x,y,z,v in product((-1,1),states,states,reports,reports):
        p = pair(u,x,y,z,v)
        assert (p>=floor) == (z!=x[1] and v!=y[1])
        assert p >= 0
    print("1800 support tests")


def trial():
    source = run_path(str(Path(__file__).with_name("i20-synth-boundary.py")))
    shapes = list(source["matchings"](range(4)))
    x = np.array(list(product((-1,1),repeat=4)))
    n = len(shapes)
    p = np.ones((n,len(x)))/len(x)
    desc = np.zeros((n,4),int)
    for h,shape in enumerate(shapes):
        for i,j,t in shape:
            p[h] *= 1+t*x[:,i]*(x[:,j] if i!=j else 1)/5
            if i == j:
                desc[h,i] = t
            else:
                desc[h,i] = (j+2)*t
                desc[h,j] = (i+2)*t
    assert np.max(abs(p.mean(axis=0)-1/16)) < 1e-12
    mismatch = (desc[:,None,:] != desc[None,:,:]).sum(axis=2)
    true, masses, weights = [], [], []
    for r in range(16):
        mask = [(r>>i)&1 for i in range(4)]
        compat = np.all(x[:,None,:]*mask == x[None,:,:]*mask,axis=2)
        mass = p@compat
        masses.append(mass)
        for i in range(4):
            if mask[i]:
                continue
            vals = ((p*x[:,i])@compat)/mass
            ref = np.zeros_like(vals)
            for h,a in enumerate(desc[:,i]):
                if abs(a)<=1:
                    ref[h] = a/5
                else:
                    j = abs(a)-2
                    ref[h] = np.sign(a)*mask[j]*x[:,j]/5
            assert np.max(abs(vals-ref))<1e-12
            weights.append(float(weight(sum(mask),3-sum(mask))))
            true.append((vals,mass))
    table = np.stack([v for v,_ in true],axis=-1)
    wt = np.array(weights)
    for x0 in range(len(x)):
        s = table[:,x0,:]*np.sqrt(wt)
        sq = (s*s).sum(axis=1)
        dist = sq[:,None]+sq[None,:]-2*s@s.T
        assert np.min(dist-mismatch/100)>-1e-12
    rng = np.random.default_rng(1201)
    for b in (1,2,3,7,17,91,201,-5):
        if b > 0:
            joint = np.eye(b)[rng.permutation(n)%b].T/n
        else:
            joint = rng.dirichlet(np.ones(-b),n).T/n
        post = joint/joint.sum(axis=1,keepdims=True)
        def mutual(r):
            m = masses[r]
            return (p*np.log2(m)).sum()/n-((joint@p)*np.log2(post@m)).sum()
        I = [mutual(r) for r in range(16)]
        deficit = I[15]-sum(I)/16
        chain = sum(float(weight(r.bit_count(),3-r.bit_count()))*(I[r|1<<i]-I[r])/2
                    for r in range(16) for i in range(4) if not r>>i&1)
        assert abs(chain-deficit)<1e-12
        pred = np.stack([(post@(v*m))/(post@m) for v,m in true],axis=-1)
        mse = err = 0
        for j in range(len(x)):
            scores = np.sum((table[:,None,j,:]-pred[None,:,j,:])**2*wt,axis=-1)
            best = scores.argmin(axis=0)
            mass = joint.T*p[:,j,None]
            mse += (scores*mass).sum()
            err += (mismatch[:,best]*mass).sum()
        assert err <= 400*mse+1e-11
        assert mse <= 4*np.log(2)*deficit+1e-11
        print("bins",b,"drop, MSE, descriptor errors",*(round(a,7) for a in (deficit,mse,err)))


if __name__ == "__main__":
    masks()
    scores()
    trial()
