"""Nested oversized projection replay and reverse conditional covariance."""
import numpy as np


def test(seed, n=10, D=2):
    rng = np.random.default_rng(seed)
    product = np.array([1.])
    other = np.array([1.])
    for _ in range(n):
        product = np.kron(product, rng.dirichlet([.4, .4]))
        other = np.kron(other, rng.dirichlet([.4, .4]))
    psi = np.sqrt(.55*product+.45*other)
    noisy = np.sqrt(.99*psi**2+.01*rng.dirichlet([.1]*len(psi)))
    gap = np.linalg.norm(psi-noisy)
    output = []
    for cap in [2, 8, 16]:
        U = np.ones((1, 1))
        removed = discarded = tail = 0.
        head = variance = 0.
        cores = []
        for t in range(1, n+1):
            V = np.kron(U, np.eye(2))
            X = noisy.reshape(2**t, -1)
            P = psi.reshape(X.shape)
            L = V.T@X
            gram = L@L.T
            s, H = np.linalg.eigh(gram)
            H = H[:, ::-1][:, :cap if t < n else 1]
            if t == n:
                assert np.linalg.norm(gram-H@H.T@gram) < 1e-10
            # Sum the independent conditional products analytically.
            # Probabilities can vanish, so restrict to their supports.
            cond = X**2 / np.sum(X**2, axis=0, keepdims=True)
            normal = np.sqrt(cond)
            Z = np.divide(V[:, None, :], normal[:, :, None],
                          out=np.zeros((*X.shape, V.shape[1])), where=normal[:, :, None] > 0)
            moment = (cond[:, :, None]*Z).sum(0)
            reproduced = (moment.T*np.sum(X**2, axis=0))@moment
            assert np.max(abs(gram-reproduced)) < 1e-10
            var = np.max(np.sum(cond[:, :, None]*Z**2, axis=0))
            variance = max(var, variance)
            assert var <= 1+1e-10
            U = V@H
            cores.append(H.reshape(-1, 2, H.shape[1]))
            def lose(A):
                return V@(V.T@A)-U@(U.T@A)
            delta = lose(X)
            err = lose(X-P)
            right = np.linalg.svd(P, full_matrices=False)[2][:D]
            head += np.linalg.norm(delta@right.T)**2
            residual = P-P@right.T@right
            discarded += np.linalg.norm(delta)**2
            removed += np.linalg.norm(err)**2
            tail += np.linalg.norm(residual)**2
        assert head <= n*D/cap + 1e-10 and removed <= gap**2 + 1e-10
        assert discarded <= head+2*tail+2*removed+1e-10
        assert abs(1-discarded-float((U.T@noisy).item())**2) < 1e-10
        # Right Gram change of coordinates and forward replay.
        Y = np.ones((1, 1))
        blocks = []
        for A in reversed(cores):
            M = np.vstack([Y@A[:, a, :].T for a in range(2)])
            q, s, v = np.linalg.svd(M, full_matrices=False)
            rank = int(np.sum(s > 1e-11))
            Y = s[:rank, None]*v[:rank]
            blocks.append(q[:, :rank].reshape(2, -1, rank))
        state = np.ones((1, 1))
        for B in reversed(blocks):
            state = np.einsum('xr,ajr->xaj', state, B).reshape(-1, B.shape[1])
        assert np.max(abs(state[:, 0]**2-U[:, 0]**2)) < 1e-9
        output.append(round(discarded, 7))
    return output


if __name__ == "__main__":
    results = [test(seed) for seed in range(12)]
    print("seed 0 losses", results[0], "12-seed maxima", np.max(results, axis=0))
