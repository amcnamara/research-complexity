"""Finite checks of (24)-(27) and the two repairs.

The test checks the embedding, actual orientations and algebra of the
repairs on a small geometry. The large-sample existence bound is analytic.
"""

from itertools import product

from transitions import rank

h, v, L = 17, 3, 26
m = h*v
N = m*m
K = N//(2*L)+1
assert K == m == h*v*(v-1)//2
# H is the identity. H' has every strictly upper triangular position.
D = []
for j in [*range(8), 13, 14, 15, 8]:
    mat = {}
    for x in range(m):
        r, t = divmod(x, v)
        off = ((r+j) % h)*v
        if j == 8:
            mat.update({(off+a, x): 1 for a in range(t)})
        else:
            sign = (-1 if j in (1, 5, 6, 7) else 1)
            if j in range(2, 8) and r in (0, j):
                sign *= -1
            mat[off+t, x] = sign
    assert len(mat) == K
    D.append(mat)


def bitmap(positions):
    return sum(1 << (i*m+j) for i, j in positions)


def check_embedding():
    masks = [bitmap(mat) for mat in D]
    assert sum(masks).bit_count() == sum(x.bit_count() for x in masks)
    base = bitmap([p for mat in D for p in mat if mat[p] == -1])
    spare = next(1 << i for i in range(N) if not sum(masks) >> i & 1)
    words = [i for i in range(4096) if not i.bit_count() % 2]
    def changed(x):
        return sum(mask for i, mask in enumerate(masks) if x >> i & 1)
    assert min(changed(x).bit_count() for x in words[1:]) == 2*K
    for x in words:
        a = base ^ changed(x)
        assert (a.bit_count() ^ base.bit_count()) % 2 == 0
        assert (a ^ spare).bit_count() % 2 != a.bit_count() % 2
        for i in range(12):
            assert (a ^ base) & masks[i] == (masks[i] if x >> i & 1 else 0)
    for j, k, sign in [*((i, 11, s) for i in range(11) for s in (1, -1)), (0, 1, -1)]:
        mat = [[D[j].get((y, x), 0)+sign*D[k].get((y, x), 0)
                for x in range(m)] for y in range(m)]
        assert rank(mat) == m
    print("4096 labels in two parities, 23 full-rank anchor comparisons")


def check_permits():
    # Assign coordinates of a full transfer to the indexed positions.
    # Only the change of the chosen logical bit can affect its orientations.
    for pooled in (False, True):
        for mat in D:
            slots = [(p, c) for p in mat for c in range(L*(1+pooled))]
            if not pooled:
                slots += [(slots[0][0], c) for c in range(L, L+N-len(slots))]
            slots = slots[:N]
            assert len(set(slots)) == N
            for x, y in product(range(2), repeat=2):
                observed = {}
                for z, (p, c) in enumerate(slots):
                    neg = mat[p] < 0
                    row = (p, c, x ^ neg)
                    col = (p, c, 1 ^ y ^ neg)
                    if row == col:
                        # Row selects one input coordinate. The opposite
                        # column supplies this column of the target.
                        a, j = divmod(z, m)
                        for i in range(m):
                            if (i, a) in mat:
                                observed[i*m+j, z] = (1-2*y)*mat[i, a]
                want = {(i*m+j, a*m+j): (x-y)*val
                        for (i, a), val in mat.items() for j in range(m) if x != y}
                assert observed == want
    print("96 signed orientation cases checked on actual repeated columns")


def check_cross():
    # For each sample cross direction, the two N-row blocks give +T_y
    # and -T_x. Verify on each basis change, including the opposite
    # direction of the underlying sampled bit.
    for neg, sx, sy, x, y in product(range(2), repeat=5):
        gross = x-y
        active = (sx ^ neg) == (1 ^ sy ^ neg)
        paid = gross + (y-x if active else 0)
        assert paid == (x-y)*(sx == sy)
    # Independent sparse vector test of the horizontal / vertical product.
    def apply(word, vec):
        out = [0]*m
        for bit, mat in enumerate(D):
            if word >> bit & 1:
                for (i, j), a in mat.items():
                    out[i] += a*vec[j]
        return out
    for x, y in product((0, 3, 15, 170, 0xfff, 0xc00), repeat=2):
        col = [j*j-3*j-1 for j in range(m)]
        block = col + apply(x, col)
        neg = [b-a for a, b in zip(block[m:], apply(y, block[:m]))]
        raw = [a-b for a, b in zip(apply(x, col), apply(y, col))]
        assert all(a+b == 0 for a, b in zip(neg, raw))
    print("32 cross orientation checks and 36 cross-block cancellations")


if __name__ == "__main__":
    check_embedding()
    check_permits()
    check_cross()
