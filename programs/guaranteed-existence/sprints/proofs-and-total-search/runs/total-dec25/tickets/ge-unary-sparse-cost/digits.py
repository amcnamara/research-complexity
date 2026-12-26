"""Check centered residues and the sensitivity/price tradeoff with integer arithmetic."""
from fractions import Fraction as F
from itertools import product


def residue(a, i):
    m = 1 << i
    r = abs(a) % m
    r = r if 2*r <= m else r-m
    return r if a >= 0 else -r


def digits():
    for a in range(-1024, 1025):
        rs = [F(abs(residue(a, i)), 2**i) for i in range(1, 25)]
        assert sum(rs) <= abs(a).bit_count()
        allowed = sum(j+2 for j in range(12) if (abs(a) >> j) & 1)
        assert sum(i*r for i, r in enumerate(rs, 1)) <= allowed
    print("residue sums and weighted sums through modulus 2^24")


def chain(h):
    # Offset one. Each layer has two bits, each encoded by a private parity pair.
    # Use the complete table of mismatches for each local comparison.
    def count(z):
        return (z[0] ^ z[1]) + (z[2] ^ z[3])

    tables = []
    coeffs = []
    for j in range(h+1):
        a = max(0, j-1)*4
        b = min(h, j+1)*4
        local = {}
        for w in product(range(2), repeat=b-a):
            left = count(w[:4]) if j else 2
            diff = left-1 if j == h else left+1-2*count(w[-4:])
            if diff:
                # Each copy is a signed power of two. No merging is needed.
                weight = (1 if diff > 0 else -1)*2**j
                coeffs.extend([(weight, b-a)]*abs(diff))
                local[w] = (weight, abs(diff))
        tables.append((a, b, local))
    for i in range(1, h+2):
        rows = {}
        total = sum(abs(residue(c, i)) for c, _ in coeffs)
        for x in product(range(2), repeat=4*h):
            active = [table[x[a:b]] for a, b, table in tables if x[a:b] in table]
            assert sum(c*r for c, r in active) == 1
            value = sum(residue(c, i)*r for c, r in active)
            assert value % 2**i == 1
            assert value == (1+2**i*(1-count(x[4*i-4:4*i])) if i <= h else 1)
            rows[x] = (value, active)
        essential = [j for j in range(4*h)
                     if any(rows[x[:j]+(1-x[j],)+x[j+1:]][0] != rows[x][0] for x in rows)]
        assert essential == (list(range(4*i-4, 4*i)) if i <= h else [])
        assert 2**i*len(essential) <= sum(w*abs(residue(c, i)) for c, w in coeffs)
        fibers = {}
        for x, (value, active) in rows.items():
            key = tuple(x[j] for j in essential)
            assert fibers.setdefault(key, value) == value
            assert sum(F(residue(c, i)*r, fibers[key]) for c, r in active) == 1
        assert sum(F(total, abs(v)) for v in fibers.values()) <= (2**len(essential))*total
    print("dyadic comparison tables", h, "layers,", len(coeffs), "terms,", 2**(4*h), "inputs")


def dense():
    # The four refinements use different cubes. No identical columns to merge.
    for h in range(2, 65):
        a = sum(4**j for j in range(h))
        for i in range(4, 2*h+1, 2):
            for x, u, v in product(range(2), repeat=3):
                terms = [(a, x*u), (a, x*(1-u)), (a, x*v), (a, x*(1-v)), (-2*a, x)]
                assert sum(c*w for c, w in terms) == 0
                assert sum(residue(c, i)*w for c, w in terms) == 2**i*x
    print("dense signed zero blocks through 64 pairs of digits")


if __name__ == "__main__":
    digits()
    for h in (1, 2, 3):
        chain(h)
    dense()
