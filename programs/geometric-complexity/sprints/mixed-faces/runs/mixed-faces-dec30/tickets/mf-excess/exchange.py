"""Exact controls for exchange.md and centers.md, including off-section slacks."""
from fractions import Fraction as F
from itertools import product

def cap_tests():
    counts = [0, 0]
    for cell_cap in (False, True):
        for s in range(1, 6):
            for cell in range(s+1):
                cap = cell if cell_cap else s
                faces = set()
                for z in range(cap+1):
                    for left in range(z+1):
                        for first in range(cell+z+1):
                            f = first, cell+z-first, left, z-left, cap-z
                            a, b, c, d, e = f
                            assert min(f) >= 0 and a+b-c-d == cell
                            if f.count(0) == 1:
                                faces.add(f.index(0))
                            if cell_cap:
                                for t in range(-2, 3):
                                    # Center and arbitrary signed perturbation in sixths.
                                    cost = (2+t)*(a+b)+(2-t)*(c+d)+4*e
                                    assert cost == (6+t)*cell
                            counts[cell_cap] += 1
                if cell == 3 and s == 5:
                    assert faces == set(range(5))
                if not cell_cap:
                    # This full-support fiber works even when the cell vanishes.
                    f = (2*cell+s, 2*cell+s, s, s, 2*s)  # in fourths
                    assert min(f) > 0
                    assert sum(f[:2]) - sum(f[2:4]) == 4*cell
                    assert sum(f[2:]) == 4*s
    return counts

def walls():
    count = 0
    for x1, x2, x3 in product((-1, 1), repeat=3):
        for cell in range(5):
            # Units of 1/32.
            a = (16 + 2*x1)*cell
            c, d = (1+x2)*cell, (1+x3)*cell
            b = 32*cell + c + d - a
            assert min(a,b,c,d) >= 0
            assert a <= 18*cell and b <= 22*cell
            assert c <= 2*cell and d <= 2*cell
            for cap in (cell, 4):
                assert 32*cap - c - d >= 0
                if not cell:
                    assert all(z == 0 for z in (a,b,c,d))
                count += 1
    return count

def characters(m, k):
    assert m % k == 0 and m >= 2*k
    blocks = [((1 << k)-1) << base for base in range(0, m, k)]
    pool = [i for i in range(1, 1 << m) if i.bit_count() % 2 == 0
            and sum(bool(i & block) for block in blocks) >= 2]
    used, fingerprints = set(), []
    for a in range(m):
        avail = (i for i in pool if not i & (1 << a) and i not in used)
        for b, u, v in product(range(m), (0,1), (0,1)):
            x, y = 1 << a, 1 << (m+b)
            # Fourier expansion in quarters of a cell indicator.
            coeff = {0:1, x:2*u-1, y:2*v-1, x|y:(2*u-1)*(2*v-1)}
            for multiplier in (2, 1, 1):
                pivot = next(avail)
                used.add(pivot)
                # New independent coordinate is cell times (base + scale*character).
                terms = {index ^ pivot: w*multiplier for index, w in coeff.items()}
                assert not (set(terms) & set(coeff))
                fingerprints.append((pivot, set(coeff) | set(terms), terms[pivot]))
    assert len(used) == 12*m*m
    for pivot, support, coeff in fingerprints:
        assert support & used == {pivot}
        assert coeff != 0
    return len(used)

def payments():
    count = 0
    for s in range(1, 6):
        for x, y in product(range(s+1), repeat=2):
            for z in range(max(0, x+y-s), min(x, y)+1):
                for u, v in ((x,y),(y,x)):
                    for q in (0, 1):
                        p = z if q == 0 else s-x-y+z
                        opposite = u-z if q == 0 else v-z
                        mismatch = u if q == 0 else s-u
                        assert p + opposite == mismatch
                        assert p - q*mismatch == z - q*v
                        assert min(p, opposite) >= 0
                        for t in (-1, 0, 1):
                            assert (1+t)*p + opposite + (1-q*t)*mismatch == (
                                2*mismatch + t*(z-q*v))
                        count += 1
    return count

def fragment():
    # For a full single pair of k-bit blocks at one label all table
    # rows are singleton indicators. Each positive coefficient is forced.
    for k in range(1, 7):
        count = sum((x & 1) == 1 and (y & 1) == 1
                    for x, y in product(range(1 << k), repeat=2))
        assert count == 4**(k-1)
        assert F(count, 2**k) == F(2**k, 4)
    return k

if __name__ == "__main__":
    print("loose and cell cap samples", cap_tests())
    print("sections", walls())
    print("independent pivots", characters(16, 8), characters(16, 4))
    print("masked payments", payments())
    print("fragment sizes", fragment())
