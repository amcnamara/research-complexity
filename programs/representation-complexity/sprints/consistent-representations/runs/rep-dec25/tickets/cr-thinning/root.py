"""Exact digit tests for root.md, plus small complex contractions (Python 3.13, NumPy)."""
from collections import Counter
from math import comb

import numpy as np


def select(colors):
    """The sides are named after seeing the balanced edge, before observing data."""
    b = len(colors) // 6
    for side in (0, 1):
        first = [k for k in range(3*b) if colors[k] == side]
        last = [k for k in range(3*b, 6*b) if colors[k] != side]
        if len(first) >= b and len(last) >= b:
            return first[:b], last[:b]
    raise ValueError("no separated digits")


def gates(b, first, last, i, j):
    # Pairs are (decimal five-bit address, final physical bit).
    def digits(start, keep, arg, negate):
        for k in range(start, start+3*b):
            if k in keep:
                bit = (arg >> keep.index(k)) & 1
                yield (3, 0)
                yield (6, bit if negate else 1-bit)
            else:
                yield (6, 0)
                yield (6, 1)
    yield (10, 0)
    yield from digits(0, first, i, False)
    yield (5, 1)
    yield from [(6, 0)] * 2
    yield from [(5, 1)] * 143
    yield (9, 0)
    yield (5, 0)
    yield from digits(3*b, last, j, True)
    yield from [(5, 0)] * 71
    yield from [(6, 0)] * 2
    yield (9, 0)


def raw(program, n):
    """All n² inputs in parallel. The scale makes every division exact."""
    x, y = None, None
    scale = 8*n
    for a, z in program:
        if a == 10:
            assert z == 0
            x = np.zeros((72, n*n), dtype=np.int64)
            x[0] = scale
            y = np.zeros((144, n*n), dtype=np.int64)
            ix = iy = 0
        elif a == 3:
            assert z == 0 and not np.any(y % 2)
            y //= 2
        elif a == 5:
            if z:
                iy = (iy+1) % 144
            else:
                ix = (ix+1) % 72
        elif a == 6:
            assert not np.any(x[ix] % 4)
            y[iy] += (1-2*z)*(x[ix]//4)
        else:
            assert a == 9 and z == ix == iy == 0 and not np.any(y[72:])
            x[:] = y[:72]
            y.fill(0)
    assert not np.any(x[1:]) and not np.any(y)
    return x[0], scale


def digits_test():
    counts = Counter()
    for b in (1, 2, 3):
        pairs = set()
        for mask in range(1 << (6*b)):
            if 2*b <= mask.bit_count() <= 4*b:
                colors = tuple((mask >> k) & 1 for k in range(6*b))
                left, right = select(colors)
                assert len(set(colors[k] for k in left)) == 1
                assert all(colors[k] != colors[left[0]] for k in right)
                pairs.add((tuple(left), tuple(right)))
                counts["balanced colorings"] += 1
        n = 2**b
        i, j = np.indices((n, n)).reshape((2, -1))
        for first, last in sorted(pairs):
            word = list(gates(b, first, last, i, j))
            assert len(word) == 223+12*b
            # Second frame of each slot after Reset or the fixed middle.
            free = {2+2*k+(148 if k >= 3*b else 0) for k in first+last}
            variable = {t for t, (_, d) in enumerate(word) if np.ndim(d)}
            assert variable == free
            encoded = sum(word[t][1] << m for m, t in enumerate(sorted(free)))
            assert np.array_equal(np.sort(encoded), np.arange(n*n))
            value, scale = raw(word, n)
            assert np.array_equal(value*2*n, (i-j)*scale)
            assert 24*int(value@value) == scale**2*(n*n-1)
            counts["full programs"] += n*n
            counts["slot selections"] += 1
        assert len(pairs) <= comb(3*b, b)**2
    return counts


def spectral_test():
    for b in range(2, 9):
        n = 2**b
        grid = np.arange(n, dtype=np.int64)
        signed = grid[:, None] - grid[None, :]
        dist = abs(signed)
        assert np.array_equal(np.diff(dist, n=2, axis=0), 2*np.eye(n, dtype=int)[1:-1])
        assert np.linalg.matrix_rank(signed) == 2
        assert np.linalg.svd(dist, compute_uv=False)[n-3] >= 0.5-1e-9
        for w in range(1, n//4):
            assert (n-2-w)/4 >= 1/4
    return 7


def contracts():
    """Repeated contractions, normalized by the full complex Frobenius norm."""
    rng = np.random.default_rng(7193)
    count = 0
    for width, n, copies in [(1, 4, 4), (2, 4, 3), (2, 8, 2), (3, 8, 2)]:
        d = abs(np.arange(n)[:, None] - np.arange(n))
        psi = d / np.linalg.norm(d)
        top = sum(np.linalg.svd(psi, compute_uv=False)[:width]**2)
        for _ in range(10):
            f = np.ones(1)
            for t in range(2*copies):
                shape = (f.shape[-1], n, width if t < 2*copies-1 else 1)
                core = rng.normal(size=shape) + 1j*rng.normal(size=shape)
                f = np.tensordot(f, core, axes=1)
            f = f[..., 0] / np.linalg.norm(f)
            for step in range(copies):
                f = np.tensordot(psi, f, axes=2)
                assert np.linalg.norm(f)**2 <= top**(step+1)+1e-12
                count += 1
    return count


if __name__ == "__main__":
    print(dict(digits_test()))
    print("spectra", spectral_test(), "contractions", contracts())
