"""Small controls for the real equations, conditional representatives and fibers."""
from itertools import product
from math import comb, exp, log


def displacement():
    # Small version of one layer. Keep 4 inputs, compress their sum to
    # 3 digits, and use every binary subset sum of these digits. Each
    # new sum gets two bits. The proof uses different asymptotic constants.
    subsets = list(product(range(2), repeat=3))
    examples = []
    for x in product(range(2), repeat=4):
        digits = tuple((sum(x) >> i) & 1 for i in range(3))
        totals = [sum(a*b for a, b in zip(digits, z)) for z in subsets]
        out = tuple((s >> i) & 1 for s in totals for i in range(2))
        examples.append(x+digits+out)
    n = 0
    for coeffs in product(range(-2, 3), repeat=4):
        # Signed combinations, not just differences of binary generators.
        v = [sum(c*word[j] for c, word in zip(coeffs, (examples[i] for i in (1, 3, 7, 15))))
             for j in range(23)]
        assert sum(v[:4]) == v[4]+2*v[5]+4*v[6]
        nonzero = 0
        for j, z in enumerate(subsets):
            val = sum(a*b for a, b in zip(v[4:7], z))
            assert val == v[7+2*j]+2*v[8+2*j]
            nonzero += val != 0
        assert nonzero >= 4 or not any(v[4:7])
        if sum(a != 0 for a in v[:4]) == 1:
            assert nonzero >= 4
        if any(v[:4]):
            assert sum(a != 0 for a in v[:4]+v[7:]) >= 2
            n += 1
    # Ordinary parity alone would allow this real displacement.
    assert [i+j-k for i, j, k in zip((1, 1, 0), (1, 0, 1), (0, 1, 1))] == [2, 0, 0]
    assert 5+log(4**4)+80*log(2)-180*log(2) < -80*log(2)
    assert 2*(255/768-1/8)**2 > log(2)/10
    assert (1+log(256))/256 < log(2)/20
    assert (1-exp(-2))/2 > 1/3
    print("signed real displacement examples", n)


def conditional():
    # Coordinates followed by the independently varying mass column.
    points = [x+(z,) for x in product(range(2), repeat=4) for z in (-1, 0, 1)
              if (2*x[0]+x[1]+x[2]-x[3]+z) % 3 == 0]
    scores = list(product((-1, 0, 1), repeat=4))
    tested = tied = 0
    for ref in points:
        for allowed in product(range(2), repeat=4):
            group = [p for p in points if all(a or x == y
                     for a, x, y in zip(allowed, p, ref))]
            cache = {}
            for w in scores:
                inside = tuple(u*a for u, a in zip(w, allowed))
                if inside not in cache:
                    def inner(p):
                        return sum(u*x for u, x in zip(inside, p))-p[-1]
                    cache[inside] = max(group, key=inner)

                def total(p):
                    return sum(u*x for u, x in zip(w, p))-p[-1]
                best = total(cache[inside])
                assert max(map(total, group)) == best
                if max(map(total, points)) == best:
                    tied += sum(total(p) == best for p in group) > 1
                tested += 1
    print("conditional rows and tied groups at the global maximum", tested, tied)


def patterns():
    # A pair of unrelated affine spaces yields the span of their two
    # directions and their offset difference. The eight readings are
    # four original and four leaf coordinates.
    directions = ((1, 1, 0, 1, 1, 0, 0, 1),
                  (2, 0, -1, 0, 2, 0, 0, 0),
                  (0, 1, 1, 0, 0, 1, 1, 0))
    supports = {}
    for coeffs in product(range(-5, 6), repeat=3):
        col = tuple(sum(a*b for a, b in zip(coord, coeffs)) for coord in zip(*directions))
        support = tuple(u != 0 for u in col)
        keep = [bits for bits in product(range(2), repeat=4)
                if tuple(a*b for a, b in zip(bits, col)) == col[4:]]
        assert len(keep) <= 2**(4-sum(support[:4]))
        if keep:
            assert supports.setdefault(support, keep) == keep
    assert len(supports) <= sum(comb(8, j) for j in range(4))
    print("realized feasible support pairs", len(supports))


def pyramids():
    # Path with disjoint edges. Toggling one free bit at both endpoints
    # replaces one label at each affected vertex. Distinct toggles have
    # disjoint supports. Enumerate the apex edges in this coordinate basis.
    checks = 0
    for size in range(2, 8):
        base = [(1,)+x for x in product(range(2), repeat=size-1)]
        for x in base:
            a = (1-sum(x),)+tuple(2*b-1 for b in x[1:])
            assert [y for y in base if sum(u*v for u, v in zip(a, y)) >= 0] == [x]
            assert sum(u*v for u, v in zip(a, x)) == 0
            checks += 1
    # All outside-slot choices in a small instance give different quotient
    # locations. Reserved slots are unrestricted.
    base = [(1,)+x for x in product(range(2), repeat=3)]
    points = [(0,)*4]+base
    for p in points:
        a = tuple(2*b-1 for b in p)
        score = lambda y: sum(u*v for u, v in zip(a, y))
        assert [y for y in points if score(y) == max(map(score, points))] == [p]
    locations = set(product(points, repeat=3))
    assert len(locations) == 9**3
    print("apex edges and quotient locations", checks, len(locations))


if __name__ == "__main__":
    displacement()
    conditional()
    patterns()
    pyramids()
