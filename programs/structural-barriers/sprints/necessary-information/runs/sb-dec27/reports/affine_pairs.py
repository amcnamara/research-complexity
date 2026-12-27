"""Exact finite controls for the affine coloring comparison."""
from itertools import product
from fractions import Fraction

def inner(a, b):
    return (a & b).bit_count() & 1

def project_tests():
    # Fix a slot. In all other slots the same projection is still legal.
    count = 0
    for normal in range(1, 16):
        for e in (1, 2, 4, 8):
            if not normal & e:
                continue
            for z, row in product(range(16), repeat=2):
                bit = inner(normal, z)
                proj = z ^ (e if bit else 0)
                assert inner(normal, proj) == 0
                assert inner(row, z) ^ inner(row, proj) == bit * inner(row, e)
                count += 1
    return count

def pair_tests():
    n = 3
    universe = range(n)
    label = lambda i, j: 1 << (n*i+j)
    off = [(i, j) for i, j in product(universe, repeat=2) if i != j]
    count = 0
    for r in universe:
        # The observer set consists of both non-anchor positions.
        g = set(universe) - {r}
        normal = sum(label(i,j) for i,j in product(universe, repeat=2)
                     if i == j or i not in g or j not in g)
        for target, bias, coeff, u in product(sorted(g), range(2), (1,2,3), (0,1)):
            s = {r, target}
            for tape in range(64):
                z = [0]*n
                tags = [0]*n
                for b, (i, j) in enumerate(off):
                    if (tape >> b) & 1:
                        z[i] ^= label(i,j) ^ label(i,i)
                        tags[i] ^= int(i in g and j in g)
                sent = observed = 0
                for i in universe:
                    if i == r:
                        continue
                    e = label(r,i)
                    proj = z[i] ^ (e if tags[i] else 0)
                    assert not inner(proj, normal)
                    # Two scalar slots, all nonzero linear parts, arbitrary
                    # off-diagonal filler. Complete the diagonal to its color.
                    rows = [((tape + 5*i + 7*v)*101) & 511 for v in (0,1)]
                    change = (coeff & -coeff).bit_length() - 1
                    if inner(coeff, sum(inner(x,e)<<v for v,x in enumerate(rows))) ^ bias != int(i in s):
                        rows[change] ^= e
                    for v, row in enumerate(rows):
                        if (coeff >> v) & 1:
                            sent ^= inner(row,z[i])
                            if v == u:
                                # Pick either completion of the restriction.
                                row ^= normal
                            observed ^= inner(row,proj)
                    observed ^= bias * tags[i]
                assert sent ^ observed == tags[target]
                count += 1
    return count

def collision_tests():
    # One public bit per ordered pair, four positions, two report cells.
    # Enumerate the entire tag and cell law on three eligible positions.
    trials = hits = 0
    for tags, cells in product(product(range(2), repeat=3),repeat=2):
        trials += 1
        hits += any(tags[i] == tags[0] and cells[i] == cells[0] for i in (1,2))
    assert Fraction(hits, trials) == 1 - Fraction(3,4)**2
    assert Fraction(hits, trials) <= Fraction(2,4)
    # The number of address bits saved is the logarithm of the report length.
    for m in range(3, 128):
        q = 1 << ((m.bit_length()-1))
        length = m - (q.bit_length()-1) + 4
        assert (1 << length)*q == 16*(1 << m)
    return trials, hits

def common_view():
    # Same set of questions and same restriction for each of three targets.
    n, g, r = 4, {0,1,2}, 3
    normal = sum(1 << (i*n+j) for i,j in product(range(n), repeat=2)
                 if i == j or i not in g or j not in g)
    count = 0
    for i, bias in product(sorted(g), range(2)):
        s = {r,i}
        for h, j in product(range(n), repeat=2):
            e = 1 << (h*n+j)
            active = h != j and h in s and j in s
            base = e if bias else 0
            row = base ^ (normal if active else 0)
            assert inner(row,e) ^ bias == active
            assert row ^ base in (0,normal)
            count += 1
    return count

if __name__ == "__main__":
    print("projection, tags, collision trials and hits, shared rows",
          project_tests(), pair_tests(), collision_tests(), common_view())
