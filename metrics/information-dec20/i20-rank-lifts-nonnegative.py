"""Diagnostics for the nonnegative cut-rank bound. Requires NumPy."""
from itertools import product
from math import pi
import numpy as np


rng = np.random.default_rng(42122026)


def singular(a):
    return np.linalg.svd(a, compute_uv=False)


def s4(a):
    return np.linalg.norm(a.T @ a)**0.5


def triangular_test():
    # Exhaust every support staircase on a 5 x 4 matrix.
    from itertools import combinations_with_replacement

    rows, cols = 5, 4
    count, gain = 0, 0.
    for heights in combinations_with_replacement(range(rows+1), cols):
        keep = np.arange(rows)[:, None] < np.array(heights)
        for _ in range(16):
            a = rng.integers(-32, 33, (rows, cols))
            b = a * keep
            assert np.array_equal(np.triu(b.T @ b), np.triu(b.T @ a))
            assert ((b.T @ b)**2).sum() <= 2*((b.T @ a)**2).sum()
            assert s4(b) <= np.sqrt(2)*s4(a)+1.e-12
            gain = max(gain, s4(b)/s4(a))
            count += 1
    print(f"nested masks {count}, maximum observed gain {gain:.6g}")


def probability_vectors(k, count):
    x = np.exp(rng.uniform(-70., 0., (k, count)))
    x *= rng.random(x.shape) > 0.21
    x[:, 0] += 1.e-14
    x[:, -1] = 0.
    return x/x.sum(axis=1, keepdims=True)


def simplex_test():
    worst, integral = 0., 0.
    for r in range(1, 8):
        a, b = probability_vectors(r, 31), probability_vectors(r, 28)
        weights = np.exp(rng.uniform(-50., 0., r))
        weights /= weights.sum()
        table = (a.T*weights) @ b
        z = np.sqrt(weights).sum()

        def latents(x):
            parts = (np.sqrt(weights)[:, None]*x)/z
            mu = parts.sum(axis=0)
            return mu, np.divide(parts, mu, out=np.full_like(parts, 1/r),
                                 where=mu > 0)

        mu, f = latents(a)
        nu, g = latents(b)
        s = f.T @ g
        root = np.sqrt(table)
        assert np.linalg.norm(z*np.sqrt(np.outer(mu, nu))*np.sqrt(s)-root) < 1.e-12
        signs = np.array(list(product([-1, 1], repeat=r)))
        assert np.max(abs((signs @ f).T @ (signs @ g) / len(signs) - s)) < 1.e-13
        test = rng.normal(size=s.shape)
        c = 2**(r/2)
        for t in (1.e-15, .125, 1., 1.e6, 1.e35):
            e = np.exp(-t*s)
            assert s4(e*test) <= c*s4(test)+1.e-12
            assert s4(-np.expm1(-t*s)*test) <= min(t*c, 1+c)*s4(test)*(1+1.e-12)
        ev = singular(root)
        worst = max(worst, np.linalg.norm(ev, 4/3))
        assert np.linalg.norm(ev, 4/3) <= 2*c*np.sqrt(r)
        for d in range(1, len(ev)):
            assert np.sum(ev[d:]**2) <= np.linalg.norm(ev, 4/3)**2/np.sqrt(d)+1.e-14
        # Integrate after t = exp(u), keeping the tail loss explicit.
        approx = np.zeros_like(s)
        for u in np.arange(-80., 80., .125):
            approx += -np.expm1(-np.exp(u)*s)*np.exp(-u/2)*.125/(2*np.sqrt(pi))
        integral = max(integral, np.max(np.abs(approx-np.sqrt(s))))
    assert integral < 1.e-12
    print(f"simplex ranks 1–7, max S4/3 {worst:.7g}, Laplace error {integral:.3g}")


def rounding_test(n=10, d=2):
    # Independently perturbed cuts of a mixture of binary product laws.
    def word(a):
        x = np.ones(1)
        for p in a:
            x = np.kron(x, [p, 1-p])
        return x

    base = np.mean([word(row) for row in rng.uniform(.01, .99, (4, n))], axis=0)
    psi = np.sqrt(base)
    nested = np.ones((1, 1))
    losses, errors, tails = [], [], []
    for t in range(1, n):
        alt = .998*base + .002*word(rng.uniform(.01, .99, n))
        errors.append(.5*np.sum(np.abs(alt-base)))
        l, s, _ = np.linalg.svd(np.sqrt(alt).reshape(2**t, -1), full_matrices=False)
        tails.append(np.sum(s[d:]**2))
        v = l[:, :d]
        flat = psi.reshape(2**t, -1)
        losses.append(np.linalg.norm(flat-v @ (v.T @ flat))**2)
        j = np.kron(nested, np.eye(2))
        projected = j @ (j.T @ v)
        basis, vals, _ = np.linalg.svd(projected, full_matrices=False)
        nested = basis[:, vals > 1.e-12]
        assert np.linalg.norm(flat-nested @ (nested.T @ flat))**2 <= sum(losses)+1.e-12
    phi = (nested @ (nested.T @ flat)).ravel()
    phi /= np.linalg.norm(phi)
    tv = np.sum(np.abs(base-phi**2))/2
    assert tv <= np.sqrt(sum(losses))+1.e-12
    assert np.sqrt(sum(losses)) <= np.sqrt(2*sum(errors))+np.sqrt(sum(tails))+1.e-12
    # Generate from orthonormal right supports, checking the entire word law.
    right = [phi.reshape(1, -1)]
    for t in range(1, n):
        _, s, vh = np.linalg.svd(phi.reshape(2**t, -1), full_matrices=False)
        right.append(vh[s > 1.e-11])
        assert len(right[-1]) <= d
    right.append(np.ones((1, 1)))
    branch = np.ones((1, 1))
    for before, after in zip(right, right[1:]):
        w = before @ np.kron(np.eye(2), after.T)
        assert np.linalg.norm(w @ w.T-np.eye(len(before))) < 1.e-11
        branch = (branch @ w).reshape(-1, len(after))
    assert np.linalg.norm(branch.ravel()-phi) < 1.e-11
    print(f"all {2**n} words D={d}, TV {tv:.6g}, residual budget {np.sqrt(sum(losses)):.6g}")


if __name__ == "__main__":
    triangular_test()
    simplex_test()
    rounding_test()
