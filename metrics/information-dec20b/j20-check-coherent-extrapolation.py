"""Dual trace stress with swap and inaccessible memory directions."""
import numpy as np


def trnorm(A):
    return np.abs(np.linalg.eigvalsh(A)).sum()


def close(x,y):
    assert np.allclose(x,y,atol=1e-10,rtol=1e-10)


def test(d):
    I=np.eye(d)
    J=np.eye(d*d)
    swap=J.reshape((d,d,d,d)).transpose(1,0,2,3).reshape(J.shape)
    W=swap/(d*d)
    dual=(swap-J/d)/(1+1/d)
    close(np.max(np.abs(np.linalg.eigvalsh(dual))),1)
    close(np.trace(dual.reshape(d,d,d,d),axis1=0,axis2=2),0)
    close(np.trace(dual@W),1-1/d)
    close(trnorm(W-J/(d*d)),1-1/d)
    # The test sign has imaginary off-diagonal entries.
    h=np.kron(np.eye(d//2),np.array([[0,-1j],[1j,0]]))
    out=np.trace((np.kron(I,h)@W).reshape(d,d,d,d),axis1=1,axis2=3)
    close(out,h/(d*d))
    close(trnorm(out),1/d)
    # Slice followed by the dual tester contracts to the traceless
    # projection divided by (1+1/d)*d^2. Its real trace is the pairing.
    close((d*d-1)/((1+1/d)*d*d),np.trace(dual@W))


def invisible(bypass, rng):
    # Order is private bit, inaccessible bit, tester bypass, next input.
    # The old private bit becomes the response, the input the new private bit.
    n=2*2*bypass*2
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    x=(z+z.conj().T).reshape(2,2,bypass,2,2,2,bypass,2)
    # Subtract the conditional expectation onto the visible algebra.
    marg=np.trace(x,axis1=1,axis2=5)
    for i in range(2):
        x[:,i,:,:, :,i,:,:]-=marg/2
    # Apply a joint coherent operation split across two successive calls.
    # It never touches the inaccessible bit.
    width=2*bypass
    for _ in range(4):
        x=x.transpose(3,1,2,0,7,5,6,4)
        U=np.linalg.qr(rng.normal(size=(width,width))+
                       1j*rng.normal(size=(width,width)))[0]
        V=np.kron(np.eye(4),U)
        x=(V@x.reshape(n,n)@V.conj().T).reshape(x.shape)
        close(np.trace(x,axis1=1,axis2=5),0)


if __name__=="__main__":
    rng=np.random.default_rng(442)
    for d in (2,4,6,8,12):
        test(d)
    for r in (1,2,5,13,23):
        invisible(r,rng)
    print("5 complex swap obstructions, 20 null-space feedback steps")
