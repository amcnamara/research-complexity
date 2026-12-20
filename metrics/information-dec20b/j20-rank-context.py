"""Small exhaustive controls for public reference projection. Diagnostic budgets."""
from fractions import Fraction as F
from itertools import product
import numpy as np


def bits(n):
    return list(product(range(2), repeat=n))


def word_test(n, prune, cap, empirical=False):
    # Current context is the previous bit. P differs from H by an endpoint
    # parity readout. The final fair reference is allowed to differ slightly
    # from the population marginal here; check cube bounds directly.
    def reference(t, s):
        z = 0.5 if t == n-1 else (0.125 if s == 0 else 0.75)
        return [1-z, z]

    def good(t, s):
        return not (prune and t == 2 and s == 1)

    def likelihood(t, s, w):
        z = 1.
        for a in w:
            z *= reference(t, s)[a]
            s = a
            t += 1
        return z

    words = bits(n)
    h = np.array([likelihood(0, 0, w) for w in words])
    p = h*np.array([1+0.625*(-1)**sum(w) for w in words])
    active = np.array([all(good(t, w[t-1] if t else 0) for t in range(n)) for w in words])
    target = p*active
    A = np.dot(h, (p/h)**3)
    assert abs(p.sum()-1) < 1e-12 and A < 4
    next_basis = {s: np.ones((1, 1)) for s in range(2)}
    losses = []
    clipped = 0
    rng = np.random.default_rng(2403)
    for t in reversed(range(n)):
        pi = p.reshape(1 << t, -1).sum(axis=1)
        refs = h.reshape(1 << t, -1).sum(axis=1)
        base = target.reshape(1 << t, -1)
        rhs = p.reshape(1 << t, -1)
        contexts = np.arange(1 << t) % 2
        loss = 0.
        basis = {}
        for s in range(2 if t else 1):
            idx = np.where(contexts == s)[0]
            suffix = bits(n-t)
            remaining = [all(good(t+j, w[j-1] if j else s)
                             for j in range(n-t)) for w in suffix]
            hs = np.array([likelihood(t, s, w) for w in suffix])
            g = np.kron(np.eye(2), next_basis[0])
            for a, pa in enumerate(reference(t, s)):
                sl = slice(a*len(suffix)//2, (a+1)*len(suffix)//2)
                k = next_basis[a].shape[1]
                g[sl, a*k:(a+1)*k] = next_basis[a]/np.sqrt(pa)
            assert np.allclose(g.T @ (hs[:, None]*g), np.eye(g.shape[1]))
            clipped += np.count_nonzero(np.abs(g) > cap)
            obs = np.clip(g, -cap, cap)*np.array(remaining)[:, None]
            f = rhs[idx] @ obs / pi[idx, None]
            gram = f.T @ (pi[idx, None]*f)
            # Compute the pair law separately for a direct check.
            joint = rhs[idx].T @ (rhs[idx]/pi[idx, None])
            assert np.allclose(gram, obs.T @ joint @ obs)
            assert np.linalg.matrix_rank(gram, tol=1e-10) <= 4
            c = (base[idx] @ g)/refs[idx, None]
            past = np.array([all(good(j, u[j-1] if j else 0) for j in range(t))
                             for u in bits(t)])[idx]
            d = pi[idx]/refs[idx]*past
            assert np.dot(refs[idx], d**3) <= A+1e-9
            bias = np.sum(refs[idx, None]*(c-d[:, None]*f)**2)
            assert bias <= g.shape[1]*(A/cap)**(2/3)+1e-10
            if t:
                est = gram
                if empirical:
                    draws = rng.multinomial(30000, np.r_[joint.ravel(), max(0, 1-joint.sum())])
                    values = draws[:-1].reshape(joint.shape)/30000
                    est = obs.T @ ((values + values.T)/2) @ obs
                # Rank at most four (last bit and accumulated parity).
                v = np.linalg.eigh(est)[1][:, -4:]
                basis[s] = g @ v
                proj = v @ v.T
                e = f-f @ proj
                zeta = np.linalg.norm(gram-est, ord=2)
                assert np.sum(pi[idx, None]*e**2) <= 2*len(proj)*zeta+1e-9
                assert np.sum(refs[idx, None]*(d[:, None]*e)**2) <= (
                    np.sqrt(2*A*len(proj)**2*cap**2*zeta)+1e-8)
                loss += np.sum(refs[idx, None]*(c-c @ proj)**2)
            else:
                coef = p @ obs
                estimated = h*(g @ coef)
                loss += np.sum((c-coef)**2)
        next_basis = basis
        losses.append(loss)
    direct = np.sum((estimated-target)**2/h)
    assert abs(direct-sum(losses)) < 1e-9
    if cap > 1e4 and not empirical:
        assert direct < 1e-12
    return clipped, direct


def diagnostic_context():
    ntests, cells, largest = 0, 0, 0.
    for n in (5, 6, 7, 8):
        for prune, cap, sampled in product((False, True), (0.7, 3, 1e5), (True, False)):
            clipped, cost = word_test(n, prune, cap, sampled)
            cells += clipped
            ntests += 1
            largest = max(largest, cost)
    assert cells > 0 and largest > 0.01
    print(ntests, "projection runs;", cells, "clipped entries; max squared loss", largest)


def access():
    checks = 0
    for d in range(1, 11):
        for w in bits(d):
            pending, prob = F(1), F(0)
            for a in w:
                pending /= 2
                prob += a*pending
            assert prob == F(int("".join(map(str, w)), 2), 2**d)
            checks += 1
    # Best reconstruction of 2 independent 2-bit numbers by two codewords,
    # allowing every possible binary context map. Coordinatewise means.
    x = np.array(list(product(range(4), repeat=2)), dtype=int)
    best = F(1)
    for m in range(1, 1 << 15):
        rows = np.array([(m >> j) & 1 for j in range(16)], dtype=bool)
        err = F(0)
        for group in (x[rows], x[~rows]):
            err += int((group**2).sum())-F(int((group.sum(axis=0)**2).sum()), len(group))
        best = min(best, err/(16*2*16))
    assert best == F(3, 64)
    print(checks, "exact reads; best two-label prediction error", best)


if __name__ == "__main__":
    diagnostic_context()
    access()
