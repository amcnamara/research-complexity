"""Exact checks of the fixed hit-count masks in blocks.md. No body fitting."""
from itertools import combinations, product
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def partition(n, blocks, shift):
    return [(i//n + shift) % blocks for i in range(n*blocks)]


def check():
    r, modes, d, nblocks = 17, 4, 3, 3
    pairs = list(combinations(range(d), 2))
    width = 2+d+len(pairs)
    m = width*nblocks
    gaps = list(range(m, m+nblocks-1))
    selectors = list(range(m+nblocks-1, m+nblocks-1+modes))
    pad = list(range(selectors[-1]+1, 3*r))
    counts = [0]*6
    rivalkinds = set()

    def make_masks(parts):
        table = {}
        for j in range(m):
            for l, gap in enumerate(gaps):
                mask = {j, gap}
                for i, a in enumerate(selectors):
                    if (parts[i][j] > l) != (i >= modes//2):
                        mask.add(a)
                mask.update(pad[:r-len(mask)])
                assert len(mask) == r
                table[j, l] = mask
        return table

    # The second assignment moves every letter of the selected
    # block. The left/right alternatives and mode reversals both occur.
    for shifts in product(range(nblocks), repeat=modes):
        pi = [partition(width, nblocks, j) for j in shifts]
        first = make_masks(pi)
        for i, pin in enumerate(selectors):
            rev = i >= modes//2
            rho = pi.copy()
            rho[i] = partition(width, nblocks, shifts[i]+1)
            rival = make_masks(rho)
            for s in range(nblocks):
                group = [j for j in range(m) if pi[i][j] == s]
                assert len(group) == width
                fixed = ({pin} | {j for j in range(m) if j not in group
                                 and ((pi[i][j] < s) != rev)} |
                         {k for l, k in enumerate(gaps) if (s <= l) != rev})
                zero = set(range(3*r))-fixed-set(group)
                assert len(zero) >= r+2
                l = s if rho[i][group[0]] > s else s-1
                constants = [len(fixed & rival[j, l]) for j in group]
                assert set(constants) <= {0, 2}
                rivalkinds.update(constants)
                counts[0] += 1
                for x in product((0, 1), repeat=d):
                    vals = [int(constants[0] == 2), *x, 1-x[0],
                            *((1-x[a])*(1-x[b]) for a, b in pairs)]
                    active = fixed | {j for j, bit in zip(group, vals, strict=True) if bit}
                    assert all(g(len(active & mask)) == 0 for mask in first.values())
                    counts[1] += len(first)
                    assert g(len(active & rival[group[0], l])) == 1
                    for j, h, bit in zip(group, constants, vals, strict=True):
                        assert g(len(active & rival[j, l])) == (bit if h == 2 else 1-bit)
                        counts[2] += 1
                    for w, (a, b) in enumerate(pairs):
                        z = group[d+2+w]
                        u, v = group[a+1], group[b+1]
                        for small in ({u, v, z}, {pin, u, z}, {pin, v, z}):
                            assert g(len(active & small)) == 0
                            counts[3] += 1
                    for bits in product((0, 1), repeat=d):
                        child = {group[j+1] for j in range(d) if bits[j]}
                        child.update(sorted(zero)[:r-len(child)])
                        val = g(len(active & child))
                        assert val == g(sum(bits[j]*x[j] for j in range(d)))
                        assert val == 1-sum(bits[j]*x[j] for j in range(d)) + sum(
                            bits[a]*bits[b]*(vals[d+2+w]+x[a]+x[b]-1)
                            for w, (a, b) in enumerate(pairs))
                        counts[4] += 1
    assert rivalkinds == {0, 2}
    # Check the binomial family bound in the small labeled-block space.
    for m, h, s in [(6, 2, 1), (6, 3, 1), (8, 2, 2)]:
        ref = [i*h//m for i in range(m)]
        near = 0
        for word in product(range(h), repeat=m):
            if sorted(word) != ref:
                continue
            if max(sum(x == i and x != y for x, y in zip(ref, word))
                   for i in range(h)) <= s:
                near += 1
        assert near <= sum(comb(m, j)*(h-1)**j for j in range(min(m, s*h)+1))
        counts[5] += 1
    print("blocks, tight masks, rival readings, triples, children, size bounds", *counts)


if __name__ == "__main__":
    check()
