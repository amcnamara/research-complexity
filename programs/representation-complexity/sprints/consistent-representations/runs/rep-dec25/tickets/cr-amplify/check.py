"""Independent finite checks. Python 3.13 and NumPy, no data downloads."""
from functools import cache
from itertools import product
from math import comb, exp, log, sqrt

import numpy as np


@cache
def shapes(i, j):
    """All plane binary shapes on leaves [i,j), as pairs of child masks."""
    if j == i+1:
        return ((),)
    return tuple(left + right + (((1 << m)-(1 << i), (1 << j)-(1 << m)),)
                 for m in range(i+1, j)
                 for left in shapes(i, m) for right in shapes(m, j))


def groups(mask):
    """All set partitions with no singleton. Place the lowest bit first."""
    if not mask:
        yield ()
        return
    low = mask & -mask
    rest = mask ^ low
    sub = rest
    while sub:
        for others in groups(rest ^ sub):
            yield (low | sub,) + others
        sub = (sub-1) & rest


def verify(shape, labels):
    # A postorder visit, not a search over hull intersections.
    live = list(labels)
    marks = []
    for a, b in shape:
        below = a | b
        picked = next((g for g in live if g & below == g), None)
        if picked is not None:
            assert picked & a and picked & b
            marks.append((a, b, picked))
            live = [g for g in live if not g & below]
    assert not live
    k = len(marks)
    # Remove fixed leaves. Exactly one current payload lies in this cone.
    remaining = sum(g for _, _, g in marks)
    for a, b, g in marks:
        assert remaining & (a | b) == g
        remaining ^= g
    assert not remaining

    # Exact counts over all choices of ONE incident child edge per mark.
    counts = [0]*len(labels)
    best = 0
    for bits in product((0, 1), repeat=k):
        red = 0
        for bit, (a, b, _) in zip(bits, marks):
            red ^= (a, b)[bit]
        hits = 0
        for i, g in enumerate(labels):
            if 0 < (red & g) < g:
                counts[i] += 1
                hits += 1
        best = max(best, hits)
    assert min(counts) >= 2**(k-1)
    assert all(counts[labels.index(g)] == 2**k for _, _, g in marks)
    assert 2*best >= len(labels)+k
    return k


def enumeration():
    total = choices = 0
    for n in range(2, 9):
        ts = shapes(0, n)
        assert len(ts) == comb(2*n-2, n-1)//n
        partitions = list(groups((1 << n)-1))
        assert len(partitions) == (1, 1, 4, 11, 41, 162, 715)[n-2]
        for tree, labels in product(ts, partitions):
            k = verify(tree, labels)
            total += 1
            choices += 2**k
    print("shape/partition pairs", total, "cut choices", choices)

    n = 24
    comb_tree = tuple((1 << i, (1 << n) - (1 << (i+1))) for i in reversed(range(n-1)))
    assert verify(comb_tree, tuple(3 << i for i in range(0, n, 2))) == n//2
    # Only the root contains both leaves of any label.
    def balanced(i, j):
        if i+1 == j:
            return ()
        m = (i+j)//2
        return balanced(i, m)+balanced(m, j)+(((1 << m)-(1 << i), (1 << j)-(1 << m)),)
    assert verify(balanced(0, n), tuple((1 << i)+(1 << (i+n//2)) for i in range(n//2))) == 1


def matrix(x, left):
    axes = tuple(left)+tuple(i for i in range(x.ndim) if i not in left)
    return x.transpose(axes).reshape(2**len(left), -1)


def wrong_order():
    # A bond-two comb: carry a bit on positions 0..2 and a fresh one on 3..5.
    amp = np.zeros((2,)*6, dtype=complex)
    for i, j in product(range(2), repeat=2):
        amp[i, 0, i, j, 0, j] = (1j**(i+j))/2
    rank = np.linalg.matrix_rank
    assert max(rank(matrix(amp, range(k))) for k in range(1, 6)) == 2
    assert rank(matrix(amp, (2, 3))) == 4
    assert rank(matrix(amp, (4, 5))) == 2
    for y in product(range(2), repeat=2):
        assert rank(matrix(amp[..., y[0], y[1]], (2, 3))) <= 2
    print("middle flattening rank 4, suffix-first ranks at most 2")


def controlled():
    # Two distinct pairings. Each wrong 2|2 cut splits both fair pairs.
    amplitudes = np.zeros((2, 2, 2, 2, 2))
    for i, j in product(range(2), repeat=2):
        amplitudes[0, i, i, j, j] = amplitudes[1, i, j, i, j] = 0.5
    targets = []
    for mask in range(1, 8):
        left = [i for i in range(4) if mask & (1 << i)]
        row = [np.linalg.norm(matrix(a, left), 2)**2 for a in amplitudes]
        targets.append(row)
    assert np.isclose(np.max(np.mean(targets, axis=1)), 5/8)
    pairs = [row for i, row in enumerate(targets, 1) if i.bit_count() == 2]
    scores_sq = np.minimum(1, 2*np.array(pairs))
    assert np.isclose(scores_sq.mean(axis=1).max(), 3/4)
    assert np.isclose(scores_sq.max(axis=0).mean(), 1)
    for scores in scores_sq:
        for t in [0, 1/3, 1/2, 2/3, 1]:
            assert (np.sqrt(scores*np.array([t, 1-t])/2).sum())**2 <= scores.mean()+1e-12
    print("maximum mean squared split norm 5/8, fixed rooted bound 3/4, adaptive 1")


def phases():
    for d in (5, 7, 11, 17):
        x = np.exp(2j*np.pi*np.arange(d)/d)
        f = x[:, None]+x[None, :]
        f /= np.linalg.norm(f)
        assert np.linalg.matrix_rank(f) == 2 and np.linalg.matrix_rank(abs(f)) == d
        b = np.eye(d)/sqrt(d)
        # Projection inequality is tight here although modulus has full rank.
        assert np.isclose((b*abs(f)).sum()**2, 2/d)
    print("amplitude rank 2, modulus ranks 5, 7, 11, 17")


def thresholds():
    # Uniform duplicated d-ary symbols. Each term restricts each of s
    # duplicates to w symbols. Term supports are disjoint on the first copy.
    cases = 0
    for w, d in [(1, 4), (2, 255), (2, 256), (2, 257)]:
        alpha, beta = log(d), log(d/w)
        L = max(1, 8*log(w)/alpha)
        gamma = min(alpha/4, beta/L)
        for s in (1, 2, 7, 17):
            for weights in [(1,), (0.25, 0.25, 0.25, 0.25), (0, 0.01, 0.89, 0.1)]:
                part = (w/d)**s
                overlap = sum(min(part, z) for z in weights)
                aff2 = part*sum(map(sqrt, weights))**2
                assert overlap**2 <= aff2*(1+1e-12)
                assert aff2 <= len(weights)*exp(-s*gamma)*(1+1e-12)
                cases += 1
    print("mixture/threshold cases", cases)


if __name__ == "__main__":
    wrong_order()
    controlled()
    phases()
    thresholds()
    enumeration()
