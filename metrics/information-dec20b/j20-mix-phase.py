"""Small numerical sign generators and exact dyadic defect identities."""
from itertools import product
from math import ceil, log2, sqrt
import numpy as np


def adj(a):
    return a.conj().T


def real(a):
    return np.block([[a.real, -a.imag], [a.imag, a.real]])


def dyadic(stack, eps):
    rows, cols = stack.shape
    bits = ceil(log2(100*max(rows, cols)**2/eps))
    den = 1 << bits
    nums = np.rint(den*(1-eps)*stack).astype(np.int64).astype(object)
    defect = den**2*np.eye(cols, dtype=object) - nums.T@nums
    # Reconstruct defect with axis and signed-pair dyads.
    # Each dyad cost is an exact sum of integer squares.
    check = np.zeros_like(defect)
    count = 0
    for i in range(cols):
        for j in range(i, cols):
            if i == j:
                w = defect[i, i] - sum(abs(defect[i, t]) for t in range(cols) if i != t)
                assert w > 0
            else:
                w = abs(defect[i, j])
            squares = [1 << (k//2) for k in range(w.bit_length()) if w >> k & 1
                       for _ in range(1+k%2)]
            count += len(squares)
            total = sum(x*x for x in squares)
            check[i, i] += total
            if i != j:
                check[j, j] += total
                check[i, j] = check[j, i] = total if defect[i, j] >= 0 else -total
    assert np.array_equal(check, defect)
    return nums.astype(float)/den, defect.astype(float)/den**2, count


def trial(m, r, n, q, singular=False):
    groups = 2*m
    schedule = list(range(groups))*1
    schedule = [i for i in schedule for _ in range(r)]
    N = len(schedule)
    d = n**groups
    period = 8*m*ceil(sqrt(r))
    labels = np.array(list(product(range(q), repeat=groups)))
    modes = np.array(list(product(range(n), repeat=groups)))
    def phase(x):
        return np.exp(2j*np.pi*x)
    v = phase(modes@labels.T/q) / sqrt(q**groups)
    eye = np.eye(d)
    assert np.linalg.norm(v@adj(v)-eye) < 1e-10
    def probabilities(t):
        return abs(phase((t-np.arange(q)[:, None]/q)*np.arange(n)).sum(axis=1))**2/(n*q)
    def grid(t):
        return probabilities(t)[labels]
    noise = grid(0).prod(axis=1)
    def pay(x):
        z = ((x/q+.5)%1-.5)*period/sqrt(r)
        return m**(-3)+(abs((z[..., :m]*z[..., m:]).sum(axis=-1)) <= m**(-.5))
    scores = pay(labels)
    effect_scores = np.array([noise@pay(labels+j) for j in labels])
    E = (v*effect_scores)@adj(v)
    if singular:
        E = v[:, :1]@adj(v[:, :1])
    else:
        assert np.linalg.eigvalsh(E).min() >= m**(-3)-1e-10
    def factors(E):
        a, u = np.linalg.eigh(E)
        assert min(a) > -1e-11
        keep = a > 1e-12
        X = u[:, keep]
        return (X*np.sqrt(a[keep]))@adj(X), (X/np.sqrt(a[keep]))@adj(X), eye-X@adj(X)
    layers = []
    g, _, _ = factors(E)
    for idx in reversed(schedule):
        base = [np.diag(phase(x*modes[:, idx]/period))/sqrt(2) for x in (-1, 1)]
        E = sum(adj(b)@E@b for b in base)
        root, inv, null = factors(E)
        layer = [g@b@inv for b in base]
        assert np.linalg.norm(sum(adj(b)@b for b in layer)+adj(null)@null-eye)<1e-8
        layers.append((layer, null))
        g = root
    start = g@np.ones(d)
    start /= np.linalg.norm(start)
    target = []
    actual = []
    for word in product((0, 1), repeat=N):
        sums = np.array([sum(2*x-1 for x, j in zip(word, schedule) if j==idx)
                         for idx in range(groups)])
        if singular:
            target.append(np.prod([probabilities(t/period)[0] for t in sums]))
        else:
            tabs = [np.array([probabilities(t/period)@np.roll(probabilities(0)[::-1], j+1)
                              for j in range(q)]) for t in sums]
            target.append(scores@np.prod([tab[labels[:, i]] for i, tab in enumerate(tabs)], axis=0))
        a = start
        for x, (layer, null) in zip(word, reversed(layers)):
            assert np.linalg.norm(null@a) < 1e-8
            a = layer[x]@a
        actual.append(np.linalg.norm(a)**2)
    target = np.array(target)/sum(target)
    err = np.abs(target-actual).sum()/2
    assert err < 1e-9
    if singular:
        return len(target), 0, err, 0
    eps = .01/(8*(N+1))
    reset = np.zeros((2*d, 2*d))
    reset[0, 0] = 1
    psi, delta, count = dyadic(np.r_[start.real, start.imag][:, None], eps)
    states = [psi@psi.T + delta[0, 0]*reset]
    for layer, _ in reversed(layers):
        W, delta, c = dyadic(np.vstack(list(map(real, layer))), eps)
        count += c
        a, b = np.vsplit(W, 2)
        states = [y for s in states for y in (a@s@a.T + np.trace(s@delta)*reset, b@s@b.T)]
    approx = np.array([np.trace(x) for x in states])
    assert abs(approx.sum()-1)<1e-9
    tv = abs(target-approx).sum()/2
    assert tv < .01
    return len(target), count, err, tv


if __name__ == "__main__":
    samples = [trial(1, 3, 3, 8), trial(2, 2, 2, 4), trial(2, 2, 2, 4, True),
               trial(1, 4, 2, 4, True)]
    words, squares, err, tv = zip(*samples)
    print("words", sum(words), "reset squares", sum(squares),
          "max numerical TV", max(err), "max rounded TV", max(tv))
