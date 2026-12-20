"""Independent wire replay. Exact four-by-four game and floating circuit checks."""
from itertools import product
import numpy as np

rng = np.random.default_rng(20261220)
I = np.eye(2)
X = I[::-1]
Z = np.diag([1, -1])
tol = 2e-11


def tied():
    # H H^T = 4I gives a diagonal bound by 1/16 per question via 2ab <= a²+b².
    H = np.kron([[1,1],[1,-1]], [[1,1],[1,-1]])
    assert np.array_equal(H @ H.T, 4*np.eye(4))
    signs = np.array([1, 1, 1, -1])
    assert np.array_equal(H @ signs, 2*signs)
    assert (H*H).sum() == 16  # other optimum: Alice e_i, Bob column j divided by two
    # Exact transmission, activated at r=2^-k, inactive sends a fixed basis state.
    for k in [4, 12, 48, 192, 768]:
        r = 2.**(-k)
        tail = 3*r/4
        price = -(1-tail)*np.log1p(-tail)/np.log(2) + tail*(k+2)
        ratio = price/((r/2)*(k+1))
        assert 1.5 < ratio < 1.5 + 4/(k+1)
        print("switch exponent", k, "normalized cost", round(ratio, 6))


def gate(sender):
    # Random Hermitian generator with small phase; tensor order Alice, Bob, wire.
    z = rng.normal(size=(4,4)) + 1j*rng.normal(size=(4,4))
    d, v = np.linalg.eigh(z+z.conj().T)
    U = (v*np.exp(.011j*d)) @ v.conj().T
    U = np.kron(I, U)
    if sender == 0:
        U = U.reshape((2,)*6).transpose(1,0,2,4,3,5).reshape(8,8)
    return U


def apply(matrices, states):
    return np.einsum('nij,nj->ni', matrices, states)


def squared(v):
    return np.vdot(v, v).real


def energy(d, v, g):
    return (1+g)*squared(d)-squared(d-g*v)


def circuit(rounds, relay=False):
    # The first array index carries the four orthogonal question labels.
    labels = list(product(range(2), repeat=2))
    psi = np.array([np.sqrt([4,3][i]/28)*np.kron([1,0,0,1], [1,0])
                    for i,j in labels], dtype=complex)
    assert abs(squared(psi)-1) < tol
    answer = np.array([(-1)**(i*j)*np.kron(np.kron([Z,X][i], (4*Z+(-1)**j*3*X)/5), I)
                       for i,j in labels])
    u, g = 5/7, 3/10
    assert abs(np.vdot(psi, apply(answer,psi))-u) < tol
    if relay:
        answer = np.array([(-1)**(i*j)*np.kron(np.kron(Z,Z), I) for i,j in labels])
    history = []
    true = test = psi
    for k in range(rounds):
        sender = k%2
        choices = [gate(sender), gate(sender)]
        if relay and k == 0:
            choices[1] = np.kron(np.eye(4), X) @ choices[1]
        if relay and k == 1:
            flip = np.kron(I, np.diag([1,0]))+np.kron(X, np.diag([0,1]))
            choices[1] = np.kron(I, flip) @ choices[1]
        gates = np.array([choices[tag[sender]] for tag in labels])
        history.append((gates, true-test, 0))
        true, test = apply(gates,true), apply(gates,test)
        amplitudes = true.reshape(-1,2)
        rho = amplitudes.T @ amplitudes.conj()
        vals, basis = np.linalg.eigh(rho)
        assert tol < vals[0] < .5
        leading = basis[:,1]
        P = np.kron(np.eye(4),np.outer(leading, leading.conj()))
        P = np.repeat(P[None,:,:], 4, axis=0)
        loss = squared(true-apply(P,true))
        assert abs(loss-vals[0]) < tol
        history.append((P, true-test, loss))
        test = apply(P,test)
    b = np.vdot(true,apply(answer,true)).real
    returned = apply(answer,test)
    a = np.vdot(test,returned).real
    delta = true-test
    L = sum(item[2] for item in history)
    assert squared(delta) <= L+tol
    for U, previous, loss in reversed(history):
        after = energy(delta,returned,g)
        returned = apply(U.conj().transpose(0,2,1),returned)
        before = energy(previous,returned,g)
        assert after-before <= (g+1)*loss+tol
        delta = previous
    assert g*(1-squared(returned)) <= u-a+tol
    assert g*(b-u) <= (g+1)*L+tol
    if relay:
        assert b > u
    print(rounds, "sends, L =", round(L, 6), "bias =", round(b, 6))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    tied()
    for n in [1, 2, 5, 17, 64]:
        circuit(n)
    for n in [2, 3, 8]:
        circuit(n, relay=True)
