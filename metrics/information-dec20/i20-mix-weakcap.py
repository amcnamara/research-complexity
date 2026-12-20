"""Small deterministic controls for the tensor line-sum construction."""
from itertools import product
import math
import numpy as np


def signed_basis(l, a):
    # Only fields of sizes 2 and 4 are used in the small tests.
    def mul(x, y):
        return (x*y if min(x, y) <= 1 else
                {(2, 2): 3, (2, 3): 1, (3, 2): 1, (3, 3): 2}[x, y])
    mat = np.zeros((l*l, l*l), dtype=np.int64)
    for u, b, h in product(range(l), repeat=3):
        mat[u*l+(mul(a, u)^b), h*l+b] = (-1)**((h & u).bit_count())
    return mat


def tensor(mat, t):
    out = np.ones((1, 1), dtype=np.int64)
    for _ in range(t):
        out = np.kron(out, mat)
    return out


def binary_transform(mat):
    """Invertible mod two row operations carrying the column span upstairs."""
    n = len(mat)
    work = np.column_stack([mat % 2, np.eye(n, dtype=np.int64)])
    rank = 0
    for j in range(mat.shape[1]):
        pivots = np.flatnonzero(work[rank:, j])
        if len(pivots) == 0:
            continue
        p = rank + pivots[0]
        work[[rank, p]] = work[[p, rank]]
        hit = work[:, j] == 1
        hit[rank] = False
        work[hit] ^= work[rank]
        rank += 1
    return rank, work[:, -n:]


def gray(z, j):
    return ((z >> j) ^ (z >> (j-1))) & 1 if j else z & 1


def checks(l, t):
    q = l**t
    d = q*q
    factors = [signed_basis(l, a) for a in range(l)]
    rank, transform = binary_transform(np.hstack(factors))
    assert rank <= 3**(l.bit_length()-1)
    bases = [tensor(b, t) for b in factors]
    mat = np.hstack(bases)
    eye = np.eye(d, dtype=np.int64)
    assert np.array_equal(mat @ mat.T, q*l*eye)
    for a in range(l):
        assert np.array_equal(bases[a].T @ bases[a], q*eye)
        for b in range(a):
            assert np.all(np.abs(bases[a].T @ bases[b]) == 1)
    change = tensor(transform, t)
    bad = np.array([sum(i >= rank for i in indices)
                    for indices in product(range(l*l), repeat=t)])
    assert np.all(change @ mat % (1 << bad[:, None]) == 0)
    # Form divisible combinations spanning partial Walsh sums. Also translate
    # by a common, nonzero vector to test differences with negative entries.
    rng = np.random.default_rng(5891178)
    tested = 0
    for basis in bases:
        shaped = basis.reshape((d,) + (l, l)*t)
        for j in range(t):
            delta = shaped.sum(axis=tuple(2*i+1 for i in range(j)),
                               dtype=np.int64).reshape(d, -1)
            assert np.all(delta % (2**j) == 0)
            z = mat @ rng.integers(-4, 5, size=(l*d, 1))
            z2 = z + delta
            for i in range(j):
                assert np.all(gray(z, i) == gray(z2, i))
            diff = gray(z, j) ^ gray(z2, j)
            assert np.array_equal(diff, (delta // 2**j) % 2)
            assert np.all((change[bad > j] @ diff) % 2 == 0)
            tested += delta.shape[1]
    return tested


def gray_energy():
    z = np.arange(-65536, 65537, dtype=np.int64)
    recover = np.zeros_like(z)
    bit = np.zeros_like(z)
    energy = np.zeros_like(z)
    for j in range(19):
        b = gray(z, j)
        energy += 4**j * b
        bit ^= b
        recover += 2**j * bit
    recover -= 2**19 * bit
    assert np.array_equal(recover, z)
    assert np.all(3*energy <= 16*z*z)
    return len(z)


def coset_jensen():
    # All cosets of U tensor U in length 16, U from two binary slopes.
    gen = np.hstack([signed_basis(2, a) for a in range(2)]) % 2
    words = {0}
    for col in tensor(gen, 2).T:
        new = sum(int(bit) << i for i, bit in enumerate(col))
        words |= {x ^ new for x in words}
    dim = len(words).bit_length()-1
    assert dim == 9
    seen = set()
    count = 0
    for shift in range(1 << 16):
        if shift in seen:
            continue
        current = {x ^ shift for x in words}
        seen |= current
        # t = 1/2^9 so t^(1/R) = 1/2^16. Integer denominator 2^144.
        assert sum(1 << (9*(16-x.bit_count())) for x in current) <= (2**16+1)**9
        count += 1
    return count


def mixture():
    # First two basis vectors from both slopes and one further character.
    cols = [tensor(signed_basis(2, a), 2) for a in range(2)]
    b = np.column_stack([cols[0][:, :3], cols[1][:, :2]])
    n, q, k = 5, 4, 2
    labels = np.unique(np.array(list(product((-1, 1), repeat=n))) @ b.T, axis=0)
    words = np.array(list(product((-1, 1), (-1, 0, 1), repeat=n)))
    x, y = words[:, ::2], words[:, 1::2]
    bx, by = x @ b.T, y @ b.T
    p = np.exp2((x*y).sum(axis=1))/7**n
    off = b.T @ b - q*np.eye(n, dtype=int)
    assert np.abs(off).max() <= 1
    c = math.log(2)/q
    cross = -((x @ off)*x).sum(axis=1)/k - c*((x @ off)*y).sum(axis=1)
    total = np.zeros(len(p))
    for label in labels:
        u = label - bx
        tilt = np.log(p) + c*(u*by).sum(axis=1) - (u*u).sum(axis=1)/k
        raw = (2*bx/k+c*by) @ label + cross - (q*n+label @ label)/k - n*math.log(7)
        np.testing.assert_allclose(tilt, raw, atol=1e-12)
        total += np.exp(raw)
    tv = np.abs(p-total/total.sum()).sum()/2
    assert tv <= total.sum()-1 + 1e-12
    print("label-word pairs", len(words)*len(labels), "TV", tv)


if __name__ == "__main__":
    print("quotient columns", sum(checks(*a) for a in [(2, 2), (2, 3), (4, 2)]))
    print("Gray integers", gray_energy(), "bounded cosets", coset_jensen())
    mixture()
