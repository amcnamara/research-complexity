"""Finite controls for the one-sided covers. No large host assumptions."""
from collections import Counter
from itertools import permutations, product

Q = 4
# Three owner cycles. Cycles 0 and 1 are inside. Cycle 2 is outside.
EDGES = [(4*i+j, 4*i+(j+1) % 4) for i in range(3) for j in range(4)]
EDGES += [(2, 6), (7, 10)]
INC = [[j for j, e in enumerate(EDGES) if u in e] for u in range(12)]
DEMAND = 1 << (Q*len(EDGES))
EXTRA = list(product((2, 3), repeat=2))


def local(owner, parity, mask, shift, move=None):
    """List the boundary patterns of one owner, including a possible unit."""
    words = {0}
    for k in range(4):
        u = 4*owner+k
        if owner < 2:
            charge = (parity >> (k-1) & 1) if k else 0
            opts = [(0, 1) if j != 13 else (0,) for j in INC[u]]
            rows = [z for z in product(*opts) if sum(z) % 2 == charge]
        else:
            rows = [(0,)*len(INC[u])]
        if k == 0:
            rows += [z for i, z in enumerate(EXTRA) if mask >> i & 1]
            if move == "add":
                rows.append((0, 1))
            if move == "delete":
                rows.remove((0, 0))
        for z in rows:
            col = DEMAND if u == 0 else 0
            for j, label in zip(INC[u], z):
                name = (label + shift.get(j, 0)) % Q
                col |= 1 << (Q*j+name)
            words |= {w ^ col for w in words}
    # Filter internal equations. Every cycle cell is inside the owner.
    return frozenset(w for w in words if not w & ((1 << (12*Q))-1))


def yes(x, y, z):
    return any((a ^ b ^ DEMAND) in z for a in x for b in y)


def rank(x):
    assert len(x).bit_count() == 1
    return len(x).bit_length()-1


def neighbor_tests():
    groups = pairs = deletions = repairs = 0
    # Cyclic relabellings suffice to sweep each ordered pair at every site.
    for a, b in product(range(Q), repeat=2):
        shift = {4*i: (a+i) % Q for i in range(3)}
        shift.update({4*i+3: (b-i) % Q for i in range(3)})
        owners = []
        alt = []
        for i in range(3):
            base = []
            changed = []
            for bits in range(8 if i < 2 else 1):
                low = local(i, bits, 0, shift)
                for mask in range(16):
                    assert local(i, bits, mask, shift) == low
                    groups += 1
                base.append(low)
                if i < 2:
                    fixed = local(i, bits, 15, shift, "add")
                    assert low <= fixed and rank(fixed) <= rank(low)+1
                else:
                    fixed = local(i, bits, 0, shift, "delete")
                    assert fixed <= low and rank(low) <= rank(fixed)+1
                changed.append(fixed)
            assert len(set(map(rank, base))) == 1
            owners.append(base)
            alt.append(changed)
        for x, y in product(range(8), repeat=2):
            a0, a1, a2 = owners[0][x], owners[1][y], owners[2][0]
            good = (x.bit_count()+y.bit_count()) % 2 == 0
            assert yes(a0, a1, a2) == good
            pairs += 1
            if good:
                assert not yes(a0, a1, alt[2][0])
                deletions += 1
            else:
                assert yes(alt[0][x], a1, a2)
                assert yes(a0, alt[1][y], a2)
                repairs += 2
    print("extra settings, assignments, deletions, repairs",
          groups, pairs, deletions, repairs)


def labels():
    for second in (0, 1):
        laws = Counter((x[0], y[second])
                       for x, y in product(permutations(range(Q)), repeat=2))
        assert len(laws) == Q**2 and set(laws.values()) == {36}
    # A nonzero rectangle of coefficients has zero marginals including total.
    assert all(sum(z[i] == b for z in EXTRA) == 2
               for i, b in product((0, 1), (2, 3)))
    print("unpermuted sensitive pairs checked", 2)


def thresholds():
    pure = cases = gaps = 0
    points = list(product((0, 1), repeat=6))
    for coeff in product(range(-1, 2), repeat=6):
        scores = [sum(w*b for w, b in zip(coeff, x)) for x in points]
        for target in range(-6, 8):
            accepted = [x for x, level in zip(points, scores) if level >= target]
            if len({sum(x) % 2 for x in accepted}) == 1:
                assert len(accepted) == 1
                pure += 1
            cases += 1
    # Sweep both floor residues across a raw increase and a rank increase.
    for u, B in product((7, 8), (3, 5)):
        for r, w, dr, d in product(range(u), range(B), (0, 1, u), range(2*B, 5*B)):
            lo = r//u+w//B
            hi = (r+dr)//u+(w+d)//B
            assert hi >= lo + d//B
            for l in range(hi+2):
                for h in range(l, l+d//B-1):
                    above = (r+dr)*B + (w+d)*u >= u*B*(h+2)
                    below = r*B + w*u < u*B*l
                    if lo >= l:
                        assert above and not below
                    if hi <= h:
                        assert below and not above
                    gaps += 1
    print("threshold tests, pure nonempty, floor gaps", cases, pure, gaps)


if __name__ == "__main__":
    labels()
    neighbor_tests()
    thresholds()
