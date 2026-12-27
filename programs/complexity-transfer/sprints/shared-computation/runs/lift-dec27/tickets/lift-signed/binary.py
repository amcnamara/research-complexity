"""Integer checks for the one-active-table mass test on two addresses."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb


def restriction():
    cases = 0
    for m in range(2, 26):
        for r in range(1, m):
            for t in range(1, m+1):
                prob = sum(Fraction(comb(t, k)*comb(m-t, r-k), 2**(t-k)*comb(m, r))
                           for k in range(1, min(r, t)+1))
                assert prob <= Fraction(r, m)
                cases += 1
    print("alphabet restrictions", cases)


def sign(x, mask):
    return (-1)**((x & mask).bit_count())


def switches(bits, r):
    """Word target zero, possible by translating bits and raw polarities."""
    ok = [bits & 3 == 0] + [not (bits >> i & 1) for i in range(2, 2*r-2)]
    ok.append(bits >> (2*r-2) == 0)
    if not ok[0] and not ok[-1]:
        # In index order: zeros followed by ones.
        choices = [((1 << (len(ok)-1))-1) ^ ((1 << i)-1) for i in range(len(ok))]
    else:
        fall = ok.index(False) if False in ok else 0
        choices = [(1 << fall)-1]
    for z in choices:
        path = (z << 1) | 1
        violations = sum(int(m and (path >> j & 3) == 1) for j, m in enumerate(ok))
        assert violations == int(bits == 0)
    return choices


def pair_bits(x, u, r):
    return sum(((u >> i & 1) + 2*((u ^ x) >> i & 1)) << (2*i) for i in range(r))


def local():
    for r in (2, 3, 4):
        k = 2*r-3
        worst = Fraction()
        for x in range(1 << r):
            moments = Counter()
            for u in range(1 << r):
                choices = switches(pair_bits(x, u, r), r)
                for w in range(1, 1 << k):
                    moments[w] += Fraction(sum(sign(a, w) for a in choices), len(choices))**2
            worst = max(worst, max(moments.values()) / (1 << r))
        assert worst <= Fraction(31, 36)
        print("arity", r, "nonempty masks", (1 << k)-1, "peak second moment", worst)


def walsh(a):
    out = list(a)
    gap = 1
    while gap < len(out):
        for i in range(0, len(out), 2*gap):
            for j in range(i, i+gap):
                x, y = out[j], out[j+gap]
                out[j], out[j+gap] = x+y, x-y
        gap *= 2
    return out


def row_squares(coeff, modes):
    """Unnormalized squared norms, each Bob frequency has one Alice row."""
    result = Counter()
    for active in modes:
        for mask, c in enumerate(coeff):
            result[active & mask] += c*c
    return result


def variation(mu, names, forced=0):
    marginal = Counter()
    for x, a in enumerate(mu):
        if not x & forced:
            marginal[x & names] += a
    return sum(map(abs, marginal.values()))


def mixed():
    # One three-bit and one two-bit raw violation sharing the third bit.
    # Positions 0..7 are parity bits, 8..10 and 11 are two switch groups.
    mu = [2, -3, 0, 4, -1, 0, 2, -2, -1, 0, 1, 1, -4, 2, -1, 1]
    assert sum(mu) == 1
    size, scale, cutoff = 1 << 12, 16*8, 3
    law = [0]*size
    for x, weight in enumerate(mu):
        for u in range(16):
            word = pair_bits(x, u, 4)
            a, b = switches(word & 63, 3), switches(word >> 4, 2)
            for i, j in product(a, b):
                law[word | (i << 8) | (j << 11)] += weight*(8//(len(a)*len(b)))
    assert sum(law) == scale
    sources = [
        ((0, 1, 8), 0), ((2, 8, 9), 1 << 8), ((3, 9, 10), 1 << 9),
        ((4, 5, 10), 1 << 10), ((4, 5, 11), 0), ((6, 7, 11), 1 << 11)
    ]
    modes = [(15 << 8) | sum(1 << (2*i + (c >> i & 1)) for i in range(4))
             for c in range(16)]
    dep = [1, 1, 2, 2, 4, 4, 8, 8, 7, 7, 7, 12]
    names = [0]*size
    for mask in range(1, size):
        names[mask] = names[mask & (mask-1)] | dep[(mask & -mask).bit_length()-1]
    coeff = walsh(law)
    for mask, value in enumerate(coeff):
        if value:
            assert all(names[mask & active] == names[mask] for active in modes)
    cut = [v if names[s].bit_count() <= cutoff else 0 for s, v in enumerate(coeff)]
    post = walsh(cut)  # integer mass vector, denominator size*scale
    assert sum(post) == size*scale
    base = row_squares(cut, modes)
    for row, sq in base.items():
        hits = (row & 255).bit_count()
        bound = (scale*variation(mu, names[row]))**2 * len(modes) // (1 << hits)
        assert sq <= bound
        if row >> 8:
            assert 36*sq <= 31*bound
        if names[row].bit_count() > cutoff:
            assert sq == 0
    low = high = 0
    for indices, value in sources:
        mask = sum(1 << i for i in indices)
        projected = walsh([v if x & mask == value else 0 for x, v in enumerate(post)])
        original = walsh([v if x & mask == value else 0 for x, v in enumerate(law)])
        shifts = [f for f in range(size) if f & mask == f]
        assert len(shifts) == 8
        for s, v in enumerate(projected):
            assert 8*v == size*sum(sign(value, f)*cut[s ^ f] for f in shifts)
        tested = row_squares(projected, modes)
        before = row_squares(original, modes)
        for row, sq in tested.items():
            joint = names[row] | names[mask]
            if joint.bit_count() <= cutoff:
                low += 1
                assert sq == size*size*before[row]
                assert sq <= len(modes)*(size*scale*variation(mu, joint, names[mask]))**2
            else:
                high += 1
                # Jensen on the eight signed shifts, using only reachable rows.
                bound = 0
                for f in shifts:
                    rows = {row ^ (active & f) for active in modes}
                    assert len(rows) <= 8
                    assert all(names[r] | names[mask] == joint for r in rows)
                    bound += sum(base[r] for r in rows)
                assert 8*sq <= size*size*bound
    print("rows", len(base), "clauses", len(sources), "low", low, "crossing cutoff", high)


if __name__ == "__main__":
    restriction()
    local()
    mixed()
