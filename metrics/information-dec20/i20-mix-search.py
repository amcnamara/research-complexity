"""MIX. Run with uv run --with scipy python i20-mix-search.py.

Exploratory six-spin optimization and a deterministic counterexample to a
conditional entropy shortcut. Numerical values do not certify a global optimum.
"""

from itertools import combinations, product

import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.special import logsumexp


def entropy(p):
    return -p @ np.log(p)


def sign_cube(n):
    x = np.array(list(product([1.0, -1.0], repeat=3 * n)))
    pairs = [x[:, i] * x[:, j] for i, j in combinations(range(3 * n), 2)]
    return np.column_stack([x] + pairs), x.reshape(-1, n, 3).prod(2).sum(1)


def ratio(z):
    p = np.array([1, 1, 1, z**4, z, z, z, z])
    p /= p.sum()
    return (np.log(8) - entropy(p)) / (1 - 2 * p[4:].sum())


def field_mixture():
    x, s = sign_cube(1)
    # The same internal antiferromagnetic couplings with two different fields.
    p = []
    for h in [-0.65, 2.56]:
        score = h * x[:, :3].sum(1) - 0.64 * x[:, 3:].sum(1)
        p.append(np.exp(score - logsumexp(score)))
    weights = np.array([11, 1]) / 12
    marginal = weights @ p
    conditional = weights @ np.array([entropy(row) for row in p])
    return (np.log(8) - (entropy(marginal) + conditional) / 2) / (marginal @ s)


def test_two(c, repeats=100):
    x, s = sign_cube(2)
    rng = np.random.default_rng(73509)

    def objective(theta):
        score = x @ theta
        logp = score - logsumexp(score)
        p = np.exp(logp)
        reward = c * s - logp
        avg = p @ reward
        return 2 * np.log(8) - avg, -(p * (reward - avg)) @ x

    values = []
    for i in range(repeats):
        scale = [0.1, 0.4, 1.0, 2.5][i % 4]
        initial = scale * rng.standard_normal(x.shape[1])
        result = minimize(objective, initial, jac=True, method="BFGS", tol=1e-9)
        values.append(-result.fun)
    print(f"Best six-bit excess in {repeats} starts: {max(values):.4g}")


if __name__ == "__main__":
    estimate = minimize_scalar(
        ratio, bounds=(1e-6, 0.99), method="bounded", options={"xatol": 1e-12}
    )
    z = estimate.x
    mean = 1 - 8 * z / (3 + 4 * z + z**4)
    print(f"Numerical z={z:.9f}, slope={estimate.fun:.9f}, mean={mean:.9f}")
    print(f"Half-information shortcut fails for slopes above {field_mixture():.9f}")
    test_two(estimate.fun)
