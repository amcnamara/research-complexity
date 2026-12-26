"""Finite controls for quantitative failure of the span tests."""

import sys
from itertools import product
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tickets" / "cr-paired-chain"))
from inertia import coefficient


def check(k, length, perturb=False, reset=False):
    root = 1.0 if reset else 2**0.5
    rows, keys = [], {}
    for word in product((0, 1), repeat=k):
        label, sign, _ = coefficient(word, length, reset)
        index = keys.setdefault(label, len(keys))
        weight = root**sum(u == v for u, v in zip(word, word[1:]))
        scale = 1 + ((-1)**index)/256 if perturb else 1
        rows.append((index, sign * (weight * scale)**0.5))
    m = len(keys)
    data = np.zeros((2**k, m))
    for i, (j, x) in enumerate(rows):
        data[i, j] = x
    data = data.reshape((2,)*k + (m,))
    prob = np.array([[root, 1], [1, root]]) / (1+root)
    ranks, tests = [], []
    rng = np.random.default_rng(13)
    for i in range(k+1):
        table = data.reshape(2**i, -1)
        _, sig, right = np.linalg.svd(table, full_matrices=False)
        r = int((sig > 1e-9).sum())
        assert sig[r-1] > 1e-5 and np.all(sig[r:] < 1e-11)
        ranks.append(r)
        if i+2 > k:
            continue
        basis = right[:r].reshape(r, 2, 2, -1)
        neg = []
        for subset, b in [((0,), 0), ((1,), 1), ((0, 1), 0), ((0, 1), 1)]:
            first = sum(basis[:, a, b] for a in subset)
            form = np.einsum("ij,kj->ik", first, first)
            for a in subset:
                part = basis[:, a].reshape(r, -1)
                form -= prob[a, b] * (np.einsum("ij,kj->ik", part, part))
            neg.append(int((np.linalg.eigvalsh(form) < -1/64).sum()))
            for _ in range(10):
                prefix = np.ones(1)
                for point in rng.normal(size=(i, 2)):
                    prefix = np.kron(prefix, point)
                v = np.einsum("i,ij->j", prefix, table)
                v = np.einsum("j,kj->k", v, right[:r])
                bound = 2/255 if perturb else 0
                assert abs(np.einsum("i,ij,j", v, form, v)) <= (bound+1e-10)*(np.dot(v, v))
        tests.append(neg)
    if reset:
        assert not any(map(sum, tests)) and m == 2
    else:
        for i in range(k-2):
            assert ranks[i+2] >= 2*ranks[i]-sum(tests[i][2:])-sum(tests[i+1][:2])
        if k == 7 and length == 2:
            assert ranks[4] == 16 and tests[4][2:] == [8, 8]
    print(k, length, "perturbed" if perturb else "exact",
          "reset" if reset else "coupled", "ranks", ranks, "largest index", max(map(max, tests)))
    return 4*len(tests)


if __name__ == "__main__":
    p = 1/(1+2**0.5)
    assert (1-2*p)*(p-1/64)/4 > 1/64
    total = sum(check(k, length, perturb) for k, length in [(5, 1), (6, 2), (7, 2), (7, 3)]
                for perturb in [False, True])
    print(total + check(7, 1, reset=True), "shifted forms")
