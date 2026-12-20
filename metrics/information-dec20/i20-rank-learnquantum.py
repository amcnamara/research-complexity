"""Finite diagnostics for the learning proof. Uses the pinned rational Jacobi
routines in i20-synth-pca.py. Small tests do not instantiate the asymptotic
sample bounds or pretend to receive exact affinities from an oracle.
"""
from fractions import Fraction as F
from math import isqrt, sqrt
from pathlib import Path
from runpy import run_path
import numpy as np

pca = run_path(str(Path(__file__).with_name("i20-synth-pca.py")))
jacobi, reciprocal = pca["jacobi"], pca["reciprocal"]
rng = np.random.default_rng(1202026)


def path_test():
    # p versus fixed first bit followed by the conditional suffix q.
    p = np.array([0, 0, 0, 0, 4, 1, 2, 1], float)/8
    q = np.array([1, 0, 5, 2], float)/8
    other = np.r_[np.zeros(4), q]
    calls, stopped = 0, 0

    def estimate(table, index, k):
        nonlocal calls, stopped
        numerator, denominator = 1, 1
        while len(table) > 1:
            assert table.sum() > 0
            calls += k
            halves = np.split(table, 2)
            first = rng.binomial(k, halves[0].sum()/table.sum())
            side, index = divmod(index, len(halves[0]))
            hits = first if side == 0 else k-first
            if hits == 0:
                stopped += 1
                return F(0)
            numerator *= hits
            denominator *= k
            table = halves[side]
        return F(numerator, denominator)

    def affinity_stat(a, b):
        if a+b == 0:
            return F(0)
        squared = 4*a*b/(a+b)**2
        return F(isqrt((squared.numerator << 32)//squared.denominator), 1 << 16)

    for fixed in (0, 1):
        qfull = other if fixed else np.r_[q, np.zeros(4)]
        trials = rng.choice(8, size=4000, p=(p+qfull)/2)
        values = []
        for i in trials:
            a = estimate(p, int(i), 64)
            b = estimate(q, int(i)%4, 64) if i//4 == fixed else F(0)
            values.append(affinity_stat(a, b))
        got = float(sum(values)/len(values))
        want = np.sqrt(p*qfull).sum()
        assert abs(got-want) < .025
        print(f"fixed {fixed}, sampled affinity {got:.5g}, exact {want:.5g}")
    assert stopped > 0
    print(f"conditional next-letter draws {calls}, unseen-path stops {stopped}")


def kraus_rows(residual):
    """Exact rational pivot decomposition with binary square expansion."""
    r = residual.copy()
    for j in range(len(r)):
        pivot = F(r[j, j])
        if pivot < 0 or (pivot == 0 and any(r[j, :])):
            raise ValueError("indefinite residual")
        if pivot == 0:
            continue
        vec = r[j, :]/pivot
        r -= pivot*np.outer(vec, vec)
        a, b = pivot.numerator, pivot.denominator
        for i in range((a*b).bit_length()):
            if (a*b) >> i & 1:
                for _ in range(1+(i % 2)):
                    yield F(1 << (i//2), b)*vec
    assert not np.any(r)


def check_pivots():
    c = np.array([[F(0), F(1, 7), F(-3, 17)], [F(0), F(6, 11), F(1, 5)]])
    r = c.T @ c
    rows = list(kraus_rows(r))
    assert np.array_equal(sum(np.outer(v, v) for v in rows), r)
    for bad in ([[0, 1], [1, 0]], [[1, 2], [2, 1]]):
        try:
            list(kraus_rows(np.array(bad, dtype=object)))
        except ValueError:
            continue
        raise AssertionError("indefinite completion accepted")


def round_table(table, bits=25):
    # Controlled additive errors for the implicit Gram synthesis diagnostic.
    return np.vectorize(lambda x: F(round(x*2**bits), 2**bits), otypes=[object])(table)


def compile_test(last):
    # Tiny tests use explicit vectors to check the result after synthesis.
    prob = np.array([1, 0, 2, 1, 0, 1, 0, 3])/8
    psi = np.sqrt(prob)
    samples = [[0], [0, 1], last, [0]]
    raw, coef, frame = [], [], []
    losses = 0.
    tau = F(1, 64)
    e = F(1, 512)
    for t, names in enumerate(samples):
        x = psi.reshape(2**t, -1)[names].T
        x = x/np.linalg.norm(x, axis=0)
        raw.append(x)
        if t in (0, 3):
            coeff = np.array([[F(1)]])
        else:
            m = len(names)
            gram = round_table(x.T @ x)/F(m)
            rot, eig, _ = jacobi(gram, F(1, 2**24))
            keep = [i for i in range(m) if eig[i] >= tau]
            coeff = rot[:, keep] @ np.diag([reciprocal(m*eig[i], 30) for i in keep])
        coef.append(coeff)
        u, _, vh = np.linalg.svd(x @ coeff.astype(float), full_matrices=False)
        q = u @ vh
        frame.append(q)
        flat = psi.reshape(2**t, -1)
        losses += np.linalg.norm(flat-flat @ q @ q.T)**2

    states = [np.array([[F(1)]])]
    success = np.ones((1, 1))
    unrounded = np.ones((1, 1))
    count = 0
    for t in range(1, 4):
        width = frame[t].shape[1]
        cross = [round_table(raw[t].T @ part) for part in np.split(raw[t-1], 2)]
        blocks = [coef[t].T @ rect @ coef[t-1]/(1+e) for rect in cross]
        b = np.vstack(blocks)
        ideal = np.kron(np.eye(2), frame[t].T) @ frame[t-1]
        assert np.linalg.norm(b.astype(float)-ideal, 2) <= 2*float(e)
        r = np.eye(b.shape[1], dtype=object)-b.T @ b
        rows = list(kraus_rows(r))
        assert np.array_equal(sum(np.outer(v, v) for v in rows), r)
        count += len(rows)
        new = []
        for state in states:
            for a, op in enumerate(blocks):
                out = op @ state @ op.T
                if a == 0:
                    out[0, 0] += np.trace(r @ state)
                new.append(out)
        states = new
        success = (success @ b.astype(float).T).reshape(-1, width)
        unrounded = (unrounded @ ideal.T).reshape(-1, width)
    actual = [x.item() for x in states]
    assert sum(actual) == 1 and min(actual) >= 0
    q = np.array(actual, float)
    assert np.all(q >= success.ravel()**2-1.e-12)
    assert 1-psi @ unrounded.ravel() <= 2*losses+1.e-12
    tv = np.linalg.norm(q-prob, 1)/2
    assert tv <= 2*sqrt(losses+3*float(e))
    print(f"{count} rational reset rows, TV {tv:.6g}, projection loss {losses:.6g}")


if __name__ == "__main__":
    path_test()
    check_pivots()
    compile_test([0, 1])
    compile_test([1, 1])
