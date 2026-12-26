"""Exact small-tree checks for relative normalization and fourth-power defects."""

from fractions import Fraction as F
from itertools import product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def extend(basis, rows):
    """Orthogonalize in the original coordinates. Return only the new directions."""
    all_rows = list(basis)
    for v in rows:
        for w in all_rows:
            c = dot(v, w) / dot(w, w)
            if c:
                v = tuple(x - c*y for x, y in zip(v, w))
        if any(v):
            all_rows.append(v)
    return all_rows[len(basis):]


def slices(table, n, start, stop):
    """Columns of the flattening with the contiguous interval on the row side."""
    for left, right in product(range(1 << start), range(1 << (n-stop))):
        yield tuple(table[(((left << (stop-start)) | y) << (n-stop)) | right]
                    for y in range(1 << (stop-start)))


def contributions(table, n, shape):
    """Per input, return squares of coordinates and of the defect amplitudes."""
    def node(start, stop):
        cols = list(slices(table, n, start, stop))
        basis = extend([], cols)
        root = stop-start == n
        lengths = [dot(w, w) for w in basis]
        assert not root or sum(lengths) <= 1
        energies = {}
        slots = {}
        for x in range(1 << (stop-start)):
            energies[x] = [w[x]**2 / b for w, b in zip(basis, lengths)]
        if stop-start == 1:
            for x in energies:
                slots[x] = [1 - sum(energies[x])**2]
            return basis, energies, slots
        if shape == 'comb':
            mid = start + 1
        elif shape == 'reverse':
            mid = stop - 1
        else:
            mid = (start + stop) // 2
        a, left, ls = node(start, mid)
        b, right, rs = node(mid, stop)
        pairs = [tuple(i*j for i in u for j in v) for u in a for v in b]
        residual = extend(basis, pairs)
        assert len(basis) + len(residual) == len(pairs)
        norms = [dot(w, w) for w in residual]
        for i, j in product(left, right):
            x = (i << (stop-mid)) | j
            w = [v[x]**2 / norm for v, norm in zip(residual, norms)]
            if root:
                # The last row is a contraction, possibly strictly shorter than one.
                w += [(1-bb)*t for bb, t in zip(lengths, energies[x])]
                energies[x] = [table[x]**2]
            z = energies[x]
            pairs_sq = [u*v for u in left[i] for v in right[j]]
            assert sum(w) + sum(z) == sum(pairs_sq)
            local = [u*v for u in w for v in pairs_sq + z]
            slots[x] = ls[i] + [sum(left[i])**2*v for v in rs[j]] + local
            assert all(c >= 0 for c in slots[x])
            assert sum(slots[x]) == 1 - sum(z)**2
        assert len(set(map(len, slots.values()))) == 1
        return basis, energies, slots
    return node(0, n)[2]


def run(power, shape):
    n, budget = 6, 6
    words = range(1 << n)
    ref, target = [], []
    for x in words:
        # One live count-mod-three path. The two symbols have very different weights.
        q = F(2)**(64*(2*x.bit_count()-n)) if x.bit_count() % 3 else F(0)
        err = F((x*x+7*x) % 11 - 5, 30)
        if x in (1, 2):
            err = F(-1 if x == 1 else 1)
        ref.append(q)
        target.append(q*(1+err) if x else F(37))
    p = 2
    raw = [target[x] / q - 1 if q else F(0) for x, q in enumerate(ref)]
    assert sum(abs(z)**p for z in raw) <= budget
    exceptions = {x for x in words if (not ref[x] and target[x]) or
                  abs(raw[x])*budget > 1}
    assert exceptions == {0, 1, 2}
    e = [F(0) if x in exceptions else raw[x] for x in words]
    tensor = [z**power for z in e]
    assert dot(tensor, tensor) <= 1
    slots = contributions(tensor, n, shape)
    h = (4*power).bit_length()-1
    assert 2**h == 4*power
    for x, z in enumerate(e):
        scores = [(1+z)**2/2]
        scores += [(1-z**(2**i))**2/2**(i+1) for i in range(1, h)]
        scores += [c/2**h for c in slots[x]]
        assert sum(scores) == 1+z
        regular = ref[x] * int(x not in exceptions) * sum(scores)
        separate = sum(target[y] * int(x == y) for y in exceptions)
        assert regular + separate == target[x]
    print(shape, 'power', power, 'words', len(e), 'defect slots', len(slots[0]))


if __name__ == '__main__':
    for tree in ('balanced', 'comb', 'reverse'):
        for k in (2, 4):
            run(k, tree)
    assert sum(F(1, x) for x in (1, 4)) != F(1, 5)
    assert (1+2)**2 != 1**2 + 2**2
    # A polynomially small mean error need not make the squared tensor short.
    n = 64
    assert (1 << n) * F(1, n)**8 > 1
    for n in (2, 3):
        zero = contributions([F(0)]*(2**n), n, 'balanced')
        assert all(sum(s) == 1 for s in zero.values())
    print('Zero tensors and two-path controls passed.')
