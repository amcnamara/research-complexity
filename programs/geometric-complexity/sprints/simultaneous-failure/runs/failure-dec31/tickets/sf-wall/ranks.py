"""Exact incidence checks. The input is a face lattice given by its affine circuit."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb


def ceil_log(x):
    assert x >= 1
    return ((x.numerator - 1) // x.denominator).bit_length()


def check_interiors(groups, m):
    """Explicit disjoint point counts in fibres of the one- or two-cube."""
    seen = set()
    for fibre in groups:
        # Every three distinct corners of the square span it. In each case
        # a list of m+1 vertices with repetitions spans the face.
        support = (sorted(fibre) * (m + 1))[:m + 1]
        shift = tuple(map(sum, zip(*support, strict=True)))
        old = len(seen)
        for seq in product(fibre, repeat=4):
            code = tuple(shift[i] + sum(v[i] << j for j, v in enumerate(seq)) for i in range(m))
            assert all(0 <= x <= 16+m for x in code)
            seen.add(code)
        assert len(seen) == old + len(fibre)**4


def check_splits(vertices):
    """All fibre groups for both orientations of every nontrivial split."""
    count = 0
    h = 3 - (len(vertices).bit_length() - 1)
    for u in (1, 2):
        for left in combinations(range(3), u):
            right = tuple(i for i in range(3) if i not in left)
            rows = {x: set() for x in product(range(2), repeat=u)}
            for v in vertices:
                rows[tuple(v[i] for i in left)].add(tuple(v[i] for i in right))
            p, m = 2**u, 2**len(right)
            scale = 2**(h + 1)
            groups = defaultdict(list)
            for x, nbr in rows.items():
                if nbr:
                    groups[frozenset(nbr)].append(x)
            check_interiors(groups, len(right))
            large = {ys: xs for ys, xs in groups.items() if len(ys)*scale >= m}
            assert len(large) <= 4 * scale**4
            assert sum(map(len, large.values())) * scale >= p
            assert max(map(len, large.values())) * 4 * scale**5 >= p
            for ys, xs in large.items():
                for x, y in product(xs, ys):
                    point = dict(zip(left, x, strict=True))
                    point.update(zip(right, y, strict=True))
                    assert tuple(point[i] for i in range(3)) in vertices
            count += 1
    return count


def check_lattice():
    words = list(product(range(2), repeat=3))
    top = 255
    even = sum(1 << i for i, v in enumerate(words) if sum(v) % 2 == 0)
    odd = top ^ even
    # Proper faces omit a word of each parity. Any proper face is a simplex.
    faces = [a for a in range(1, top) if a & even != even and a & odd != odd] + [top]
    assert len(faces) == 225
    splits = sum(check_splits({v for i, v in enumerate(words) if x >> i & 1}) for x in faces)
    dim = {x: x.bit_count() - 1 if x != top else 6 for x in faces}
    below = {y: [x for x in faces if x & y == x] for y in faces}
    phi, chains, mass = {}, {}, {}
    # A small finite exponent whose normalization is checked directly.
    for y in faces:
        for x in reversed(below[y]):
            if x == y:
                phi[x, y] = chains[x, y] = 1
                continue
            phi[x, y] = sum(phi[x, z] for z in below[y] if x & z == x and dim[z]+1 == dim[y])
            # Count by the largest face z. Of the chains in [x,z], those
            # ending at z outnumber those missing z by one (the singleton).
            proper = sum((chains[x, z]+1) // 2
                         for z in below[y] if z != y and x & z == x)
            chains[x, y] = 2*proper + 1
        mass[y] = sum(Fraction(phi[x, y], 2**(16*(4 - x.bit_count().bit_length())))
                      for x in below[y])
        for f in range(dim[y]+1):
            assert sum(mass[x]*phi[x, y] for x in below[y] if dim[x] == f) <= mass[y]
    assert 1 <= mass[top] <= 2
    assert phi[next(x for x in faces if dim[x] == 0), top] == 1440
    level = {x: ceil_log(mass[top]/mass[x]) for x in faces}
    bins = 0
    for mask_base in (0, 7, top):
        masks = {x: mask_base & ~x for x in faces}
        S = {x: 2*masks[x].bit_count() + level[x] + 13*(6-dim[x]) for x in faces}
        rank = {x: masks[x].bit_count()+S[x] for x in faces}
        t = {x: masks[x].bit_count()+4*S[x] for x in faces}
        t[0] = mask_base.bit_count() + 4*max(S.values()) + 13
        for y in faces:
            weights = defaultdict(Fraction)
            for x in below[y]:
                if x != y:
                    weights[masks[x] ^ masks[y]] += Fraction(chains[x, y], 2**(S[x]-S[y]))
            assert sum(weights.values()) <= 1
            for x in [0] + below[y]:
                load = defaultdict(int)
                for z in below[y]:
                    if x & z == x:
                        load[rank[z]-rank[y]] += chains[z, y] * 2**(S[z]-S[y])
                for j, value in load.items():
                    assert value <= comb(t[x]-t[y], j)
                    bins += 1
    print(f"{len(faces)} faces, {splits} splits, {len(chains)} intervals, {bins} rank bins")


if __name__ == "__main__":
    check_lattice()
