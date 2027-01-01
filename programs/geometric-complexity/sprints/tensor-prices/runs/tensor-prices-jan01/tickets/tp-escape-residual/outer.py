"""Finite, exact reverse-grid checks. This fan is a small control."""
from fractions import Fraction as F
from itertools import product

B = 1 << 140
L = 1 << 156
SIGNS = (-1, 1)


def dot(y, p):
    return sum(a*b for a, b in zip(y, p, strict=True))


def fan():
    # Two-mask face with masks 012, 013 at r=3, k=9. In this span
    # genuine and word-nonnegative both mean two nonnegative weights
    # since the pair words 02, 03 select them individually.
    edges = [(1, 0), (0, 1), (1, 1), (1, -1), (B, 1), (B, -1), (1, B), (1, -B)]
    rays = [(s*b, -s*a) for a, b in edges for s in SIGNS]
    candidates = {tuple(sum(x*s for x, s in zip(coord, signs)) for coord in zip(*edges))
                  for signs in product(SIGNS, repeat=len(edges))}
    # Select true open winners on all subintervals via their inner rays.
    middle = [(2*B, 1), (B, 2), (2, B), (1, 2*B)]
    winners = set()
    for y in middle:
        best = max(dot(y, p) for p in candidates)
        found = {p for p in candidates if dot(y, p) == best}
        assert len(found) == 1
        winners |= found
    assert len(winners) == 4
    return rays, candidates, winners


def margin():
    rays, candidates, winners = fan()
    good = bad = ties = 0
    table = []
    for j, y in enumerate(rays):
        scale = F(1 << j, B) if j % 2 else F(B, 1+j)
        y = tuple(v*scale for v in y)
        h = max(dot(y, p) for p in candidates)
        assert h > 0
        gaps = [h-dot(y, z) for z in winners]
        if min(y) >= 0:
            assert min(gaps) == 0
            good += 1
            ties += gaps.count(0) > 1
        else:
            assert min(gaps) > 0
            table.append((h, F(1+j, 1 << j), gaps))
            bad += 1
    # Interior reference is zero. Unequal scales are restored by one row.
    mu = min(min(gaps)/height for height, _, gaps in table)
    eta = min(mu*height/weight for height, weight, _ in table)
    assert mu > 0 and eta > 0
    for height, weight, gaps in table:
        restore = mu*height-eta*weight
        for g in gaps:
            shifted = g-mu*height
            assert min(shifted, restore) >= 0
            assert shifted+restore == g-eta*weight
    return good, bad, ties, len(winners)*len(table)


def code(vectors, repeat):
    # A sparse set of one-bit positions. Duplicate positive and negative
    # digits in an unused high place force the repeated encoding.
    codeword = set()
    packed = [0, 0]
    for i, vector in enumerate(vectors):
        for j, value in enumerate(vector):
            for side in SIGNS:
                bits = max(0, side*value) + repeat*(1 << 150)
                assert bits < L
                packed[j] += side*bits*L**(1-i)
                for bit in range(bits.bit_length()):
                    if (bits >> bit) & 1:
                        codeword.add((i, j, side, bit))
    return codeword, packed


def reversed_tests():
    rows = []
    for y in fan()[0]:
        s = max(map(abs, y))
        # One exact update at q=s and, for steep normals, a second
        # representation using a contracting first update with q=1.
        choices = [[y]]
        if s == B:
            lead = tuple(x//B if abs(x) == B else 0 for x in y)
            rest = tuple(x-s*t for x, t in zip(y, lead))
            assert 4*72*max(map(abs, rest)) <= s
            choices.append([lead, rest])
        for vectors, repeat in product(choices, (0, 1)):
            word, packed = code(vectors, repeat)
            assert all((a > 0)-(a < 0) == (b > 0)-(b < 0)
                       for a, b in zip(packed, y))
            rows.append((min(y) >= 0, word, len(vectors)))
    genuine = [w for yes, w, _ in rows if yes]
    excluded = wrong_suffix = comparisons = 0
    eps = F(1, 2)
    for yes, v, length in rows:
        for scale in (F(1), F(1, B), F(B)):
            # Use an identity block on the genuine side of (4). The
            # required coefficient for each column is its signed reading.
            cost = [scale*(len(v ^ u)-eps) for u in genuine]
            assert (min(cost) < 0) == yes
            comparisons += len(cost)
            excluded += yes
            if yes and length == 1:
                # If an omitted suffix bit is admitted at half scale, it
                # pays eps at every binary comparison, even its own.
                free = (1, 0, 1, 0)
                assert free not in v
                assert min(scale*(len((v ^ u)-{free})+F(1, 2)-eps)
                           for u in genuine) == 0
                wrong_suffix += 1
    assert wrong_suffix
    return len(rows), comparisons, excluded, wrong_suffix


if __name__ == "__main__":
    print("Genuine normals, marked, genuine ties, shifted entries", margin())
    print("Codes, scaled readings, exclusions, false admissions with a free suffix",
          reversed_tests())
