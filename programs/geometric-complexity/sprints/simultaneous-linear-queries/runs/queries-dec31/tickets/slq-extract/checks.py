"""Small exact tests of cost.md and mixing.md using the standard library."""

from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import comb


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def orthogonal(rows):
    out = []
    for row in rows:
        for z in out:
            c = Fr(dot(row, z), dot(z, z))
            row = tuple(a - c*b for a, b in zip(row, z))
        if any(row):
            out.append(row)
    return out


def monomials():
    for b, d in [(5, 1), (5, 2), (5, 3)]:
        subsets = [s for k in range(d+1) for s in combinations(range(b), k)]
        xvals = list(product(range(2), repeat=b))
        rows = [tuple(int(all(x[i] for i in s)) for s in subsets) for x in xvals]
        # Restrict to indicator words. The resulting square table is triangular.
        square = [rows[xvals.index(tuple(int(i in s) for i in range(b)))]
                  for s in subsets]
        assert all(row[i] == 1 and not any(row[i+1:]) for i, row in enumerate(square))
        assert len(square) == sum(comb(b, j) for j in range(d+1))
        print("bits", b, "degree", d, "one-cell width", len(square))


# Two rows and two outputs. A sign pair and a permutation describe each axis.
axes = list(product(permutations(range(2)), product((1, -1), repeat=2)))
indices = list(product(range(2), repeat=2))


def rotate(flat, p, q):
    # P inverse times D times Q in row-major coordinates.
    row, rsign = p
    col, csign = q
    z = [0] * 4
    for i, j in indices:
        z[2*row[i]+col[j]] = rsign[i]*csign[j]*flat[2*i+j]
    return tuple(z)


def isotropy():
    # A non-coordinate plane. Check the actual projector, not only its trace.
    base = [(1, 2, -1, 4), (3, 0, 2, -5)]
    acc = [[Fr() for _ in range(4)] for _ in range(4)]
    for p, q in product(axes, repeat=2):
        ortho = orthogonal(rotate(a, p, q) for a in base)
        assert len(ortho) == 2 and dot(*ortho) == 0
        for v in ortho:
            for i, j in product(range(4), repeat=2):
                acc[i][j] += Fr(v[i]*v[j], dot(v, v))
    assert all(acc[i][j] == (len(axes)**2 // 2 if i == j else 0)
               for i, j in product(range(4), repeat=2))
    print("projector average over", len(axes)**2, "rotations is I/2")


def outer(a, j):
    return tuple(a[i] * int(k == j) for i, k in indices)


def recode():
    # Check all 16^2 grid inputs for every P and Q with one good shift.
    # Original dictionary has four vectors for each output. Which pair is used
    # depends nonlinearly on both digits. The common list is taken over outputs.
    K = 16
    b = (0x1115, 0x111A)
    assert all(2*K <= v < K**4-2*K for v in b)
    vectors = [(1, 0), (0, 1), (1, 1), (1, -1)]
    offset = (100003, -200011, 300007, 400009)
    count = 0
    lengths = set()
    for p, q in product(axes, repeat=2):
        table = {(k, j): tuple(x+y for x, y in zip(rotate(outer(a, j), p, q), offset))
                 for k, a in enumerate(vectors+[b]) for j in range(2)}
        assert all(all(v) for v in table.values())
        for a in product(range(K), repeat=2):
            y = tuple(b[i]+p[1][i]*a[p[0][i]] for i in range(2))
            assert all(K <= v < K**4-K for v in y)
            coeff = [0] * 4
            addresses = set()
            for power in (1, K, K*K, K**3):
                v, w = ((z//power) % K for z in y)
                # Coefficients scaled by two to test both bases over the integers.
                mixed = (v*w + v//3 + w//5) % 2
                terms = [(2, v+w), (3, v-w)] if mixed else [(0, 2*v), (1, 2*w)]
                for k, t in terms:
                    coeff[k] += t*power
                    addresses.update([(k, 0), (k, 1)])
            readings = {key: table[key] for key in addresses | {(4, 0), (4, 1)}}
            lengths.add(len(readings)+1)  # plus the one shared offset reading
            assert len(readings)+1 <= 4*4+2+1
            for j in range(2):
                desired = outer(a, q[0][j])
                for i in range(4):
                    val = sum(coeff[k]*(readings[k, j][i]-offset[i])
                              for k in range(4) if coeff[k])
                    val -= 2*(readings[4, j][i]-offset[i])
                    assert q[1][j]*val == 2*desired[i]
            count += 1
    assert lengths == {7, 11}
    print("exact dense recodings", count, "distinct list lengths", sorted(lengths))


def shift_boundary():
    # Fix y near the boundary. Conditioning on goodness would bias signs.
    K, a, y = 16, (15, 9), (32, 32)
    shifts = [tuple(y[i]-sign[i]*a[perm[i]] for i in range(2))
              for perm, sign in axes]
    assert all(0 <= v < K**4 for b in shifts for v in b)
    good = sum(all(2*K <= v < K**4-2*K for v in b) for b in shifts)
    assert good == 2
    print("interior preimages", len(shifts), "also good", good)


if __name__ == "__main__":
    monomials()
    isotropy()
    recode()
    shift_boundary()
