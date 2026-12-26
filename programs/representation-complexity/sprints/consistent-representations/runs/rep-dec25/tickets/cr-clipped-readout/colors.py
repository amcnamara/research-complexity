"""Check path counts, conditioning and fresh entries in a finite plane subgroup."""
from itertools import product
from fractions import Fraction as F
import numpy as np


def check_size(q, m, rng, draws=500):
    # A cyclic plane subgroup of SO(5), input point e in that plane.
    # Three slots. One index per orbit point, no rounding of that point.
    a, b = np.indices((q, q)).reshape(2, -1)
    pairs = np.stack([a, b, (1-a-b) % q], axis=-1)
    control = np.stack([a, b, (-a-b) % q], axis=-1)
    expected = []
    for p in [pairs[0], control[0]]:
        k = np.sum(pairs != p, axis=-1)
        expected.append(sum(F(int(np.sum(k == s)), m**s) for s in range(1, 4)))
    measured = []
    peak = 0
    for d in range(draws):
        colors = rng.integers(m, size=(3, q))
        slots = np.arange(3)

        def word(p):
            x, y, z = colors[slots, p].T
            return (x*m+y)*m+z

        ids = word(pairs)
        counts = np.bincount(ids, minlength=m**3)
        peak = max(peak, counts.max())
        measured.append((np.mean(counts[ids]-1), np.mean(counts[word(control)])))
        if d >= 3:
            continue
        # Check every compatible path against the chronological product.
        transitions = np.zeros((3, m, q, q), dtype=int)
        for i, g in product(range(3), range(q)):
            transitions[i, colors[i, g], np.arange(q), (np.arange(q)+g) % q] += 1
        train = (transitions[0, :, 0] @ transitions[1]).transpose(1, 0, 2)
        train = train @ transitions[2, :, :, 1].T
        assert np.array_equal(train.ravel(), counts)
        for j in np.flatnonzero(counts > 1):
            fiber = pairs[ids == j]
            seen = [set() for _ in slots]
            n = 0
            for p in fiber:
                if any(p[i] not in seen[i] for i in slots):
                    n += 1
                    for i in slots:
                        seen[i].add(p[i])
            assert len(fiber) <= n**3
    means = np.mean(measured, axis=0)
    exact = np.array([float(v) for v in expected])
    assert np.max(abs(means-exact)) < .03
    print("orbit, messages, peak", q, m, peak, "extra means", means, "prediction", exact)


if __name__ == "__main__":
    rng = np.random.default_rng(571)
    for q, m in ((19, 16), (41, 33), (83, 61)):
        check_size(q, m, rng)
